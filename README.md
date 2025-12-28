# Drowsiness Detection Project
By Tarrush Saxena

This is my project for detecting if a driver is drowsy and also guessing their age.

## How it works
I used Python and OpenCV to detect faces.
- It checks if eyes are closed to see if someone is sleeping.
- It uses a deep learning model to predict age.

## How to run it

1. Install the libraries:
   `pip install -r requirements.txt`

2. Download the data:
   `python scripts/setup_data.py`

3. Train the models (if you want to retrain):
   `python scripts/train_sleep.py`
   `python scripts/train_age.py`

4. Run the app:
   `python main.py`

## Features
- You can upload an image or video.
- You can use the webcam.
- It draws a red box if you are sleeping and checks your age.

---

## Notebooks 

I created notebooks to document the model training and evaluation:

### 1. Sleep Detection Analysis
**File:** `notebooks/01_sleep_detection_analysis.ipynb`

This notebook covers:
- Dataset exploration (MRL Eye Dataset)
- Data preprocessing and augmentation
- CNN model architecture (3 conv layers)
- Training with accuracy/loss plots
- **Confusion matrix** for Open/Closed classification
- Classification report with precision, recall, F1-score
- Sample prediction visualizations

### 2. Age Prediction Analysis  
**File:** `notebooks/02_age_prediction_analysis.ipynb`

This notebook covers:
- Dataset exploration (UTKFace Dataset)
- Age distribution analysis
- CNN model architecture (4 conv layers with BatchNorm)
- Training with MAE/loss plots
- **Predicted vs Actual scatter plot**
- Error distribution analysis
- MAE by age group breakdown
- Sample prediction visualizations

---

## Results

### Sleep Detection Model
- **Model Type:** CNN (Convolutional Neural Network)
- **Input:** 24x24 grayscale eye images
- **Classes:** Open, Closed

#### Class Distribution
![Class Distribution](assets/class_distribution_sleep.png)

#### Sample Images from Dataset
![Sample Images](assets/sample_images_sleep.png)

#### Confusion Matrix
![Confusion Matrix](assets/cm_sleep.png)

#### Sample Predictions
![Sample Predictions](assets/samples_sleep.png)

### Age Prediction Model
- **Model Type:** CNN with BatchNormalization
- **Input:** 200x200 RGB face images
- **Task:** Regression (age in years)
- **Metric:** Mean Absolute Error (MAE)

#### Age Distribution in Dataset
![Age Distribution](assets/age_distribution.png)

#### Sample Images Across Age Groups
![Sample Age Images](assets/sample_images_age.png)

#### Predicted vs Actual Age
![Predicted vs Actual](assets/cm_age.png)

#### MAE by Age Group
![MAE by Group](assets/mae_by_group.png)

#### Sample Predictions
![Age Sample Predictions](assets/samples_age.png)

## Project Structure
```
Drowsiness Detection/
├── assets/                 # Generated plots and visualizations
├── config/                 # Configuration files
├── data/
│   ├── eye_states/         # Open/Closed eye images
│   └── age_samples/        # UTKFace dataset
├── models/                 # Trained models (.h5 files)
├── notebooks/              # Jupyter notebooks (evaluation)
│   ├── 01_sleep_detection_analysis.ipynb
│   └── 02_age_prediction_analysis.ipynb
├── scripts/                # Training scripts
├── src/                    # Source code
├── main.py                 # Main application
├── requirements.txt        # Dependencies
└── README.md               # This file
```

---

## Technologies Used
- Python 3.9+
- TensorFlow/Keras
- OpenCV
- NumPy, Matplotlib, Seaborn
- Scikit-learn
