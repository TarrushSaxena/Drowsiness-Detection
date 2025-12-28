# Project by Tarrush Saxena
import os
import numpy as np
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout, BatchNormalization
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.callbacks import ModelCheckpoint, ReduceLROnPlateau
from sklearn.model_selection import train_test_split
import cv2

# Settings
IMG_HEIGHT, IMG_WIDTH = 200, 200
BATCH_SIZE = 32
EPOCHS = 25

# Paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, 'data', 'age_samples') 
MODEL_SAVE_PATH = os.path.join(BASE_DIR, 'models', 'age_predictor.h5')

def parse_filename(filename):
    """Parse UTKFace filename format: [age]_[gender]_[race]_[date].jpg"""
    try:
        age = int(filename.split('_')[0])
        # Filter out unrealistic ages
        if 0 < age < 120:
            return age
        return None
    except:
        return None

def load_data(data_dir):
    images = []
    ages = []
    
    print("Loading images from UTKFace dataset...")
    files = [f for f in os.listdir(data_dir) if f.lower().endswith(('.jpg', '.png', '.jpeg'))]
    total = len(files)
    
    for i, file in enumerate(files):
        if (i + 1) % 500 == 0:
            print(f"Loaded {i + 1}/{total} images...")
            
        age = parse_filename(file)
        if age is None:
            continue
            
        img_path = os.path.join(data_dir, file)
        img = cv2.imread(img_path)
        if img is None:
            continue
            
        img = cv2.resize(img, (IMG_WIDTH, IMG_HEIGHT))
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        
        images.append(img)
        ages.append(age)
    
    print(f"Total loaded: {len(images)} images")
    return np.array(images), np.array(ages)

def create_model():
    """Create CNN for age regression with improved architecture."""
    model = Sequential([
        Conv2D(32, (3, 3), activation='relu', input_shape=(IMG_HEIGHT, IMG_WIDTH, 3)),
        BatchNormalization(),
        MaxPooling2D((2, 2)),
        
        Conv2D(64, (3, 3), activation='relu'),
        BatchNormalization(),
        MaxPooling2D((2, 2)),
        
        Conv2D(128, (3, 3), activation='relu'),
        BatchNormalization(),
        MaxPooling2D((2, 2)),
        
        Conv2D(256, (3, 3), activation='relu'),
        BatchNormalization(),
        MaxPooling2D((2, 2)),
        
        Flatten(),
        Dense(256, activation='relu'),
        Dropout(0.5),
        Dense(128, activation='relu'),
        Dropout(0.3),
        Dense(1, activation='linear')  # Regression output
    ])
    
    # Use Adam optimizer with learning rate 0.003 with decay
    optimizer = Adam(learning_rate=0.001)
    model.compile(optimizer=optimizer, loss='mae', metrics=['mae'])
    return model

def train():
    if not os.path.exists(DATA_DIR):
        print(f"Data directory not found: {DATA_DIR}")
        print("Please run 'python scripts/setup_data.py' first.")
        return

    X, y = load_data(DATA_DIR)
    if len(X) == 0:
        print("No images found in data directory.")
        return

    # Normalize to [0, 1] as float32
    X = X.astype(np.float32) / 255.0
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    print(f"Training samples: {len(X_train)}, Test samples: {len(X_test)}")
    print(f"Age range: {y.min()} - {y.max()}")
    
    # Data augmentation for training robustness
    datagen = ImageDataGenerator(
        rotation_range=15,
        width_shift_range=0.1,
        height_shift_range=0.1,
        horizontal_flip=True,
        brightness_range=[0.8, 1.2],
        zoom_range=0.1
    )
    datagen.fit(X_train)
    
    model = create_model()
    model.summary()
    
    # Callbacks
    checkpoint = ModelCheckpoint(MODEL_SAVE_PATH, monitor='val_mae', save_best_only=True, verbose=1)
    reduce_lr = ReduceLROnPlateau(monitor='val_mae', factor=0.5, patience=3, min_lr=0.0001, verbose=1)
    
    # Train with augmentation
    model.fit(
        datagen.flow(X_train, y_train, batch_size=BATCH_SIZE),
        validation_data=(X_test, y_test),
        steps_per_epoch=len(X_train) // BATCH_SIZE,
        epochs=EPOCHS,
        callbacks=[checkpoint, reduce_lr]
    )
    print(f"Model saved to {MODEL_SAVE_PATH}")

if __name__ == "__main__":
    train()
