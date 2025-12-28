# Project by Tarrush Saxena
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import cv2
import threading
from modules.drowsiness_engine import DrowsinessEngine
import time

class DrowsinessApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Drowsiness Detection - Tarrush Saxena")
        self.root.geometry("1000x700")
        
        self.engine = DrowsinessEngine()
        
        # --- UI Components ---
        self.top_frame = tk.Frame(root, pady=10)
        self.top_frame.pack(side=tk.TOP, fill=tk.X)
        
        self.btn_img = tk.Button(self.top_frame, text="Upload Image", command=self.load_image, bg="#4CAF50", fg="white", font=("Arial", 12))
        self.btn_img.pack(side=tk.LEFT, padx=10)
        
        self.btn_vid = tk.Button(self.top_frame, text="Upload Video", command=self.load_video, bg="#2196F3", fg="white", font=("Arial", 12))
        self.btn_vid.pack(side=tk.LEFT, padx=10)
        
        self.btn_cam = tk.Button(self.top_frame, text="Start Camera", command=self.start_camera, bg="#FF9800", fg="white", font=("Arial", 12))
        self.btn_cam.pack(side=tk.LEFT, padx=10)

        self.btn_stop = tk.Button(self.top_frame, text="Stop", command=self.stop_media, bg="#f44336", fg="white", font=("Arial", 12))
        self.btn_stop.pack(side=tk.LEFT, padx=10)

        self.canvas_area = tk.Canvas(root, bg="black")
        self.canvas_area.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.status_bar = tk.Label(root, text="Ready", bd=1, relief=tk.SUNKEN, anchor=tk.W)
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)
        
        # --- State ---
        self.cap = None
        self.is_running = False
        self.thread = None
        self.current_image = None

    def load_image(self):
        self.stop_media()
        path = filedialog.askopenfilename(filetypes=[("Image Files", "*.jpg *.png *.jpeg")])
        if path:
            self.status_bar.config(text=f"Processing: {path}")
            img = cv2.imread(path)
            if img is not None:
                # Process
                processed = self.engine.process_frame(img)
                self.display_frame(processed)
                self.show_summary()

    def load_video(self):
        self.stop_media()
        path = filedialog.askopenfilename(filetypes=[("Video Files", "*.mp4 *.avi *.mkv")])
        if path:
            self.status_bar.config(text=f"Playing: {path}")
            self.cap = cv2.VideoCapture(path)
            self.is_running = True
            self.thread = threading.Thread(target=self.video_loop)
            self.thread.start()

    def start_camera(self):
        self.stop_media()
        self.status_bar.config(text="Camera Active")
        self.cap = cv2.VideoCapture(0)
        self.is_running = True
        self.thread = threading.Thread(target=self.video_loop)
        self.thread.start()

    def stop_media(self):
        self.is_running = False
        if self.cap:
            self.cap.release()
            self.cap = None
        self.canvas_area.delete("all")

    def video_loop(self):
        while self.is_running and self.cap and self.cap.isOpened():
            ret, frame = self.cap.read()
            if not ret:
                break
                
            processed = self.engine.process_frame(frame)
            self.display_frame(processed)
            
            # cv2.waitKey(1) 
            # time.sleep(0.01) 
        
        if self.is_running: # Loop finished naturally
           self.show_summary()
           self.is_running = False

    def display_frame(self, frame):
        # Resize to fit canvas
        cw = self.canvas_area.winfo_width()
        ch = self.canvas_area.winfo_height()
        
        if cw < 10 or ch < 10: return # Canvas not ready
        
        img_h, img_w = frame.shape[:2]
        ratio = min(cw/img_w, ch/img_h)
        new_w, new_h = int(img_w * ratio), int(img_h * ratio)
        
        frame_resized = cv2.resize(frame, (new_w, new_h))
        frame_rgb = cv2.cvtColor(frame_resized, cv2.COLOR_BGR2RGB)
        
        self.current_image = ImageTk.PhotoImage(image=Image.fromarray(frame_rgb))
        self.canvas_area.create_image(cw//2, ch//2, image=self.current_image, anchor=tk.CENTER)

    def show_summary(self):
        stats, total_faces = self.engine.get_stats()
        
        count_sleeping = len(stats)
        msg = f"Summary Report\n"
        msg += f"-----------------\n"
        msg += f"Total People Detected: {total_faces}\n"
        msg += f"Total Sleeping: {count_sleeping}\n\n"
        
        if count_sleeping > 0:
            msg += "Sleeping Passengers Details:\n"
            for i, s in enumerate(stats):
                msg += f"  - Person {i+1}: Age ~{s['age']}\n"
        else:
            msg += "Everyone is likely awake."

        # Use 'after' to ensure this runs on main thread
        self.root.after(0, lambda: messagebox.showinfo("Processing Complete", msg))

if __name__ == "__main__":
    root = tk.Tk()
    app = DrowsinessApp(root)
    root.mainloop()
