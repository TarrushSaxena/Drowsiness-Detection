# Script to generate Internship Report PDF
# By Tarrush Saxena

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib import colors
import os

# Output path
OUTPUT_PATH = os.path.join(os.path.dirname(__file__), 'Internship_Report.pdf')

def create_styles():
    """Create custom styles for the document."""
    styles = getSampleStyleSheet()
    
    # Title style
    styles.add(ParagraphStyle(
        name='ReportTitle',
        parent=styles['Heading1'],
        fontSize=24,
        alignment=TA_CENTER,
        spaceAfter=30,
        textColor=HexColor('#1a1a2e')
    ))
    
    # Subtitle style
    styles.add(ParagraphStyle(
        name='Subtitle',
        parent=styles['Normal'],
        fontSize=14,
        alignment=TA_CENTER,
        spaceAfter=20,
        textColor=HexColor('#4a4a4a')
    ))
    
    # Section heading style
    styles.add(ParagraphStyle(
        name='SectionHeading',
        parent=styles['Heading2'],
        fontSize=16,
        spaceBefore=20,
        spaceAfter=12,
        textColor=HexColor('#2d3436')
    ))
    
    # Body text style
    styles.add(ParagraphStyle(
        name='ReportBody',
        parent=styles['Normal'],
        fontSize=11,
        alignment=TA_JUSTIFY,
        spaceAfter=12,
        leading=16
    ))
    
    # Bullet point style
    styles.add(ParagraphStyle(
        name='BulletPoint',
        parent=styles['Normal'],
        fontSize=11,
        leftIndent=20,
        spaceAfter=6,
        leading=14
    ))
    
    return styles

def build_report():
    """Build the complete internship report."""
    doc = SimpleDocTemplate(
        OUTPUT_PATH,
        pagesize=A4,
        rightMargin=0.75*inch,
        leftMargin=0.75*inch,
        topMargin=0.75*inch,
        bottomMargin=0.75*inch
    )
    
    styles = create_styles()
    story = []
    
    # =========================================================================
    # Title Page
    # =========================================================================
    story.append(Spacer(1, 2*inch))
    story.append(Paragraph("INTERNSHIP REPORT", styles['ReportTitle']))
    story.append(Spacer(1, 0.3*inch))
    story.append(Paragraph("<b>Task 3: Drowsiness Detection System</b>", styles['Subtitle']))
    story.append(Spacer(1, 0.5*inch))
    story.append(Paragraph("Prepared by: <b>Tarrush Saxena</b>", styles['Subtitle']))
    story.append(Paragraph("Date: December 2025", styles['Subtitle']))
    story.append(PageBreak())
    
    # =========================================================================
    # Table of Contents
    # =========================================================================
    story.append(Paragraph("Table of Contents", styles['SectionHeading']))
    story.append(Spacer(1, 0.2*inch))
    
    toc_items = [
        "1. Introduction",
        "2. Background",
        "3. Learning Objectives",
        "4. Activities and Tasks",
        "5. Skills and Competencies",
        "6. Challenges and Solutions",
        "7. Outcomes and Impact",
        "8. Conclusion"
    ]
    for item in toc_items:
        story.append(Paragraph(item, styles['ReportBody']))
    story.append(PageBreak())
    
    # =========================================================================
    # 1. Introduction
    # =========================================================================
    story.append(Paragraph("1. Introduction", styles['SectionHeading']))
    story.append(Paragraph(
        """This report documents my work on Task 3 of my internship program: developing a 
        <b>Drowsiness Detection System</b>. The project aims to create a real-time application 
        that can detect if a person (typically a driver) is drowsy or falling asleep, and also 
        predict their approximate age. This is an important safety application that could help 
        prevent accidents caused by driver fatigue.""",
        styles['ReportBody']
    ))
    story.append(Paragraph(
        """The system uses computer vision techniques combined with deep learning models to 
        analyze video feeds from cameras or uploaded images and videos. It processes each frame 
        to detect faces, analyze eye states, and determine if the person appears to be sleeping. 
        Additionally, it estimates the age of detected individuals to provide demographic information.""",
        styles['ReportBody']
    ))
    
    # =========================================================================
    # 2. Background
    # =========================================================================
    story.append(Paragraph("2. Background", styles['SectionHeading']))
    story.append(Paragraph(
        """Drowsy driving is a major cause of road accidents worldwide. According to studies, 
        driver fatigue contributes to approximately 20% of all traffic accidents. Developing 
        automated systems that can detect drowsiness in real-time can significantly improve 
        road safety by alerting drivers before accidents occur.""",
        styles['ReportBody']
    ))
    story.append(Paragraph(
        """Previous approaches to drowsiness detection have included physiological sensors 
        (like EEG), vehicle-based metrics (lane deviation, steering patterns), and computer 
        vision-based methods. This project focuses on the computer vision approach, which is 
        non-intrusive and can be implemented using readily available cameras.""",
        styles['ReportBody']
    ))
    story.append(Paragraph("<b>Technologies and Frameworks Used:</b>", styles['ReportBody']))
    tech_items = [
        "• Python 3.9+ as the primary programming language",
        "• TensorFlow/Keras for deep learning model development",
        "• OpenCV for computer vision and image processing",
        "• Tkinter for the graphical user interface",
        "• NumPy for numerical computations",
        "• Matplotlib and Seaborn for data visualization"
    ]
    for item in tech_items:
        story.append(Paragraph(item, styles['BulletPoint']))
    
    # =========================================================================
    # 3. Learning Objectives
    # =========================================================================
    story.append(Paragraph("3. Learning Objectives", styles['SectionHeading']))
    story.append(Paragraph(
        """The primary learning objectives for this project were designed to build practical 
        skills in machine learning, computer vision, and software development:""",
        styles['ReportBody']
    ))
    objectives = [
        "• <b>Deep Learning Fundamentals:</b> Understanding Convolutional Neural Networks (CNNs) and their application to image classification and regression tasks.",
        "• <b>Computer Vision Techniques:</b> Learning face detection methods including Haar Cascades and DNN-based detectors, as well as eye detection algorithms.",
        "• <b>Model Training Pipeline:</b> Gaining experience in data preprocessing, augmentation, model architecture design, training, and evaluation.",
        "• <b>GUI Development:</b> Creating user-friendly interfaces using Tkinter to make the application accessible and easy to use.",
        "• <b>Real-time Processing:</b> Implementing efficient video processing pipelines that can handle real-time camera feeds.",
        "• <b>Documentation and Analysis:</b> Creating comprehensive Jupyter notebooks to document the analysis process and model evaluation."
    ]
    for obj in objectives:
        story.append(Paragraph(obj, styles['BulletPoint']))
    
    # =========================================================================
    # 4. Activities and Tasks
    # =========================================================================
    story.append(Paragraph("4. Activities and Tasks", styles['SectionHeading']))
    
    story.append(Paragraph("<b>4.1 Data Collection and Preparation</b>", styles['ReportBody']))
    story.append(Paragraph(
        """The project uses two primary datasets: the MRL Eye Dataset for sleep detection 
        (containing images of open and closed eyes) and the UTKFace Dataset for age prediction 
        (containing facial images with age labels). I developed data preprocessing pipelines 
        to organize, clean, and augment the training data.""",
        styles['ReportBody']
    ))
    
    story.append(Paragraph("<b>4.2 Sleep Detection Model Development</b>", styles['ReportBody']))
    story.append(Paragraph(
        """For the sleep detection component, I designed and trained a CNN with three 
        convolutional layers. The model takes 24x24 grayscale eye images as input and 
        classifies them as either 'Open' or 'Closed'. Data augmentation techniques including 
        rotation, shifting, and zoom were applied to improve model robustness.""",
        styles['ReportBody']
    ))
    
    story.append(Paragraph("<b>4.3 Age Prediction Model Development</b>", styles['ReportBody']))
    story.append(Paragraph(
        """The age prediction model uses a deeper CNN architecture with four convolutional 
        layers and BatchNormalization for better training stability. The model accepts 
        200x200 RGB face images and outputs a continuous age prediction. I used Mean Absolute 
        Error (MAE) as the loss function since this is a regression task.""",
        styles['ReportBody']
    ))
    
    story.append(Paragraph("<b>4.4 Detection Engine Implementation</b>", styles['ReportBody']))
    story.append(Paragraph(
        """I implemented a multi-method face detection system that first tries a DNN-based 
        detector (SSD with ResNet) for accurate detection, then falls back to Haar Cascade 
        classifiers if needed. The engine processes video frames in real-time, detecting 
        faces, analyzing eye states, and predicting ages for individuals deemed to be sleeping.""",
        styles['ReportBody']
    ))
    
    story.append(Paragraph("<b>4.5 GUI Application Development</b>", styles['ReportBody']))
    story.append(Paragraph(
        """The graphical interface allows users to upload images, videos, or use a live 
        webcam feed. It displays processed frames with bounding boxes (green for awake, 
        red for sleeping) and shows age predictions for sleeping individuals. A summary 
        report is generated at the end of processing.""",
        styles['ReportBody']
    ))
    
    story.append(Paragraph("<b>4.6 Jupyter Notebook Analysis</b>", styles['ReportBody']))
    story.append(Paragraph(
        """I created comprehensive Jupyter notebooks documenting the model training process, 
        including dataset exploration, training visualizations (loss/accuracy plots), confusion 
        matrices, classification reports, and sample prediction visualizations.""",
        styles['ReportBody']
    ))
    
    # =========================================================================
    # 5. Skills and Competencies
    # =========================================================================
    story.append(Paragraph("5. Skills and Competencies", styles['SectionHeading']))
    story.append(Paragraph(
        """Through this project, I developed and strengthened the following skills and competencies:""",
        styles['ReportBody']
    ))
    
    skills = [
        "• <b>Machine Learning:</b> Designing CNN architectures, implementing training pipelines, hyperparameter tuning, and model evaluation using metrics like accuracy, precision, recall, F1-score, and MAE.",
        "• <b>Computer Vision:</b> Face and eye detection using multiple methods (Haar Cascades, DNN), image preprocessing, color space conversions, and real-time video processing.",
        "• <b>Python Programming:</b> Object-oriented design, modular code organization, threading for concurrent processing, and effective use of libraries like TensorFlow, OpenCV, and NumPy.",
        "• <b>Data Analysis:</b> Exploratory data analysis, visualization of training metrics, interpretation of confusion matrices and error distributions.",
        "• <b>Software Engineering:</b> Creating maintainable code structure, configuration management, and building user-friendly GUI applications.",
        "• <b>Problem Solving:</b> Debugging complex issues, optimizing performance, and implementing fallback mechanisms for robustness."
    ]
    for skill in skills:
        story.append(Paragraph(skill, styles['BulletPoint']))
    
    # =========================================================================
    # 6. Challenges and Solutions
    # =========================================================================
    story.append(Paragraph("6. Challenges and Solutions", styles['SectionHeading']))
    
    story.append(Paragraph("<b>Challenge 1: Face Detection Accuracy</b>", styles['ReportBody']))
    story.append(Paragraph(
        """<i>Problem:</i> Initial face detection using only Haar Cascade classifiers was 
        unreliable in varying lighting conditions and face orientations.<br/>
        <i>Solution:</i> Implemented a hybrid detection approach that prioritizes a DNN-based 
        face detector (SSD with ResNet) and falls back to Haar Cascades. Also tried multiple 
        Haar Cascade variants to improve detection rates.""",
        styles['ReportBody']
    ))
    
    story.append(Paragraph("<b>Challenge 2: Age Prediction Stability</b>", styles['ReportBody']))
    story.append(Paragraph(
        """<i>Problem:</i> Age predictions in video feeds fluctuated rapidly between frames, 
        causing a jumpy and inconsistent user experience.<br/>
        <i>Solution:</i> Implemented a per-face age smoothing algorithm that maintains a 
        history of predictions for each detected face and outputs the moving average, 
        resulting in much smoother and more stable age displays.""",
        styles['ReportBody']
    ))
    
    story.append(Paragraph("<b>Challenge 3: Model Training with Limited Data</b>", styles['ReportBody']))
    story.append(Paragraph(
        """<i>Problem:</i> Deep learning models require substantial amounts of training data, 
        and overfitting was a concern with smaller datasets.<br/>
        <i>Solution:</i> Applied extensive data augmentation (rotation, shifting, flipping, 
        brightness adjustment, zoom) to artificially increase the effective dataset size 
        and improve model generalization.""",
        styles['ReportBody']
    ))
    
    story.append(Paragraph("<b>Challenge 4: Real-time Performance</b>", styles['ReportBody']))
    story.append(Paragraph(
        """<i>Problem:</i> Running face detection and two CNN models on each frame created 
        noticeable lag in video processing.<br/>
        <i>Solution:</i> Optimized the pipeline by only running age prediction when a 
        sleeping person is detected (not for awake individuals), reducing unnecessary 
        computation while maintaining full functionality.""",
        styles['ReportBody']
    ))
    
    # =========================================================================
    # 7. Outcomes and Impact
    # =========================================================================
    story.append(Paragraph("7. Outcomes and Impact", styles['SectionHeading']))
    story.append(Paragraph(
        """The project resulted in a fully functional drowsiness detection system with the 
        following deliverables and outcomes:""",
        styles['ReportBody']
    ))
    
    outcomes = [
        "• <b>Trained Sleep Detection Model:</b> A CNN model that classifies eye states as open or closed with good accuracy on the test set.",
        "• <b>Trained Age Prediction Model:</b> A regression model that predicts ages with reasonable Mean Absolute Error on the UTKFace dataset.",
        "• <b>Complete GUI Application:</b> A user-friendly desktop application supporting image upload, video playback, and live webcam processing.",
        "• <b>Analysis Notebooks:</b> Two comprehensive Jupyter notebooks documenting the entire training and evaluation process with visualizations.",
        "• <b>Organized Codebase:</b> Clean, modular code structure with configuration files, separate modules for engine and GUI, and training scripts."
    ]
    for outcome in outcomes:
        story.append(Paragraph(outcome, styles['BulletPoint']))
    
    story.append(Paragraph(
        """<b>Potential Real-World Impact:</b> This system could be deployed in vehicles to 
        monitor driver alertness and issue warnings when drowsiness is detected, potentially 
        preventing accidents and saving lives. It could also be used in other contexts like 
        monitoring operators of heavy machinery or workers in safety-critical roles.""",
        styles['ReportBody']
    ))
    
    # =========================================================================
    # 8. Conclusion
    # =========================================================================
    story.append(Paragraph("8. Conclusion", styles['SectionHeading']))
    story.append(Paragraph(
        """This internship task provided valuable hands-on experience in applying machine 
        learning and computer vision techniques to a real-world safety problem. I successfully 
        developed a drowsiness detection system that combines face detection, eye state 
        classification, and age prediction into an integrated application.""",
        styles['ReportBody']
    ))
    story.append(Paragraph(
        """Key takeaways from this project include the importance of robust preprocessing, 
        the value of multiple fallback mechanisms for critical systems, and the effectiveness 
        of CNN architectures for image-based classification and regression tasks. The 
        experience of building an end-to-end machine learning application—from data 
        preparation through model training to GUI deployment—has significantly enhanced 
        my practical skills in AI development.""",
        styles['ReportBody']
    ))
    story.append(Paragraph(
        """Future improvements could include implementing more sophisticated drowsiness 
        indicators (like yawn detection or head pose estimation), using larger and more 
        diverse datasets, and optimizing the system for deployment on edge devices. Overall, 
        this project has been a valuable learning experience that has prepared me well for 
        future challenges in the field of artificial intelligence and computer vision.""",
        styles['ReportBody']
    ))
    
    story.append(Spacer(1, 0.5*inch))
    story.append(Paragraph("---", styles['ReportBody']))
    story.append(Paragraph("<i>Report prepared by Tarrush Saxena</i>", styles['Subtitle']))
    
    # Build the PDF
    doc.build(story)
    print(f"Report generated successfully: {OUTPUT_PATH}")

if __name__ == "__main__":
    build_report()
