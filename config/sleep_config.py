# Project by Tarrush Saxena
import cv2

# Colors (BGR)
COLOR_AWAKE = (0, 255, 0)   # Green
COLOR_SLEEP = (0, 0, 255)   # Red
COLOR_TEXT = (255, 255, 255)

# Thresholds
SLEEP_THRESHOLD = 0.5 # Probability threshold for sleep class
EAR_THRESHOLD = 0.25  # Eye Aspect Ratio threshold (fallback)

# Model Paths
MODEL_SLEEP_PATH = 'models/sleep_detector.h5'
MODEL_AGE_PATH = 'models/age_predictor.h5'

# Image Parameters
IMG_SIZE_SLEEP = (24, 24) # Input size for sleep model
IMG_SIZE_AGE = (200, 200) # Input size for age model
