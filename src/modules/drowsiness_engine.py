# Project by Tarrush Saxena
import cv2
import numpy as np
import tensorflow as tf
import os
from config.sleep_config import *

class DrowsinessEngine:
    def __init__(self):
        # Detect faces using different models
        self.face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        )
        self.face_cascade_alt = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_frontalface_alt2.xml'
        )
        self.eye_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_eye.xml'
        )
        
        # Try using deep learning detector
        self.net = None
        self._init_dnn_detector()

        # Load models
        self.sleep_model = self._load_model(MODEL_SLEEP_PATH)
        self.age_model = self._load_model(MODEL_AGE_PATH)
        
        self.detected_stats = []
        self.total_faces = 0
        
        # Smooth out age prediction
        self.age_histories = {} 
        self.max_age_history = 15

    def _init_dnn_detector(self):
        """Initialize OpenCV face detector."""
        base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        models_dir = os.path.join(base_dir, 'models')
        
        prototxt_path = os.path.join(models_dir, 'deploy.prototxt')
        caffemodel_path = os.path.join(models_dir, 'res10_300x300_ssd_iter_140000.caffemodel')
        
        if not os.path.exists(prototxt_path) or not os.path.exists(caffemodel_path):
            print("DNN models not found. Downloading...")
            self._download_dnn_models(prototxt_path, caffemodel_path)
        
        if os.path.exists(prototxt_path) and os.path.exists(caffemodel_path):
            try:
                self.net = cv2.dnn.readNetFromCaffe(prototxt_path, caffemodel_path)
                print("DNN Face Detector loaded!")
            except Exception as e:
                print(f"DNN load failed: {e}. Using Haar Cascade.")

    def _download_dnn_models(self, prototxt_path, caffemodel_path):
        import urllib.request
        os.makedirs(os.path.dirname(prototxt_path), exist_ok=True)
        
        prototxt_url = "https://raw.githubusercontent.com/opencv/opencv/master/samples/dnn/face_detector/deploy.prototxt"
        caffemodel_url = "https://github.com/opencv/opencv_3rdparty/raw/dnn_samples_face_detector_20170830/res10_300x300_ssd_iter_140000.caffemodel"
        
        try:
            print("Downloading prototxt...")
            urllib.request.urlretrieve(prototxt_url, prototxt_path)
            print("Downloading caffemodel (~10MB)...")
            urllib.request.urlretrieve(caffemodel_url, caffemodel_path)
            print("Download complete!")
        except Exception as e:
            print(f"Download failed: {e}")

    def _load_model(self, path):
        try:
            return tf.keras.models.load_model(path)
        except Exception as e:
            print(f"Warning: Could not load model at {path}. Error: {e}")
            return None

    def process_frame(self, frame):
        h, w = frame.shape[:2]
        frame_out = frame.copy()
        current_stats = []
        faces = []
        
        # Method 1: Try DNN detector first (most accurate)
        if self.net is not None:
            blob = cv2.dnn.blobFromImage(cv2.resize(frame, (300, 300)), 1.0,
                                          (300, 300), (104.0, 177.0, 123.0))
            self.net.setInput(blob)
            detections = self.net.forward()
            
            for i in range(detections.shape[2]):
                confidence = detections[0, 0, i, 2]
                if confidence > 0.3:  # Lower threshold for better detection
                    box = detections[0, 0, i, 3:7] * np.array([w, h, w, h])
                    (x1, y1, x2, y2) = box.astype("int")
                    x1, y1 = max(0, x1), max(0, y1)
                    x2, y2 = min(w, x2), min(h, y2)
                    if x2 > x1 and y2 > y1:
                        faces.append((x1, y1, x2-x1, y2-y1))
        
        # Method 2: Fallback to Haar Cascade if DNN found nothing
        if len(faces) == 0:
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            # Try with relaxed parameters
            faces = list(self.face_cascade.detectMultiScale(
                gray, scaleFactor=1.1, minNeighbors=3, minSize=(30, 30)
            ))
            # Try alternate cascade if still nothing
            if len(faces) == 0:
                faces = list(self.face_cascade_alt.detectMultiScale(
                    gray, scaleFactor=1.1, minNeighbors=3, minSize=(30, 30)
                ))
        
        self.total_faces = len(faces)

        for (x, y, fw, fh) in faces:
            # Ensure ROI is valid
            y1, y2 = max(0, y), min(h, y + fh)
            x1, x2 = max(0, x), min(w, x + fw)
            
            face_roi_gray = cv2.cvtColor(frame[y1:y2, x1:x2], cv2.COLOR_BGR2GRAY)
            face_roi_color = frame[y1:y2, x1:x2]
            
            # Detect eyes - relaxed parameters
            eyes = self.eye_cascade.detectMultiScale(
                face_roi_gray, scaleFactor=1.1, minNeighbors=2, minSize=(15, 15)
            )
            
            # If fewer than 2 eyes detected, person might be sleeping
            is_sleeping = len(eyes) < 2
            
            color = COLOR_AWAKE
            label = "Awake"
            age = ""
            
            if is_sleeping:
                color = COLOR_SLEEP
                label = "Asleep"
                # More precise face key using smaller grid + face dimensions
                face_key = f"{x1//20}_{y1//20}_{fw//20}"
                age = self._predict_age(face_roi_color, face_key)
                current_stats.append({"age": age})
            
            # Display label (with age only if sleeping)
            display_text = f"{label}" if not is_sleeping else f"{label} Age: {age}"
            cv2.rectangle(frame_out, (x1, y1), (x2, y2), color, 3)
            cv2.putText(frame_out, display_text, (x1, y1 - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)
                            
        self.detected_stats = current_stats
        return frame_out

    def _predict_age(self, face_roi, face_key="default"):
        """Predict age with per-face smoothing for stable output."""
        if face_roi is None or face_roi.size == 0:
            return "?"
        
        if self.age_model is None:
            return 30
        
        try:
            img = cv2.resize(face_roi, (200, 200))
            img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
            img = img.astype(np.float32) / 255.0
            img = np.expand_dims(img, axis=0)
            pred = self.age_model.predict(img, verbose=0)
            raw_age = int(pred[0][0])
            raw_age = max(1, min(100, raw_age))
            
            # Per-face smoothing
            if face_key not in self.age_histories:
                self.age_histories[face_key] = []
            
            self.age_histories[face_key].append(raw_age)
            if len(self.age_histories[face_key]) > self.max_age_history:
                self.age_histories[face_key].pop(0)
            
            smoothed_age = int(sum(self.age_histories[face_key]) / len(self.age_histories[face_key]))
            return smoothed_age
            
        except Exception as e:
            print(f"Age prediction error: {e}")
            return 30

    def get_stats(self):
        return self.detected_stats, self.total_faces
