# 🤖 WRO Robot Vision  
AI-Powered Autonomous Navigation System for World Robot Olympiad (WRO)  

---

## 👥 Team Contributions  

| Team Member  | Contribution |
|--------------|--------------|
| **Dania**    | Data preprocessing, YOLO training, documentation |
| **Saif**     | EDA, project structure & GitHub, real-life integration |
| **Mohammed** | YOLO training, evaluation, documentation |
| **Joud**     | Hardware design, Raspberry Pi integration, real-world testing |

---

## 📌 Project Overview  
This project enables autonomous robots to navigate safely by detecting and classifying traffic-related markers in real time using computer vision.  
Developed for the **World Robot Olympiad (WRO) competition**, the system integrates a high-performance **YOLOv11 model** with robotics hardware to make intelligent navigation decisions.  

### 🛑 Navigation Logic  
- **greenbox** → Move Left  
- **redbox** → Move Right  
- **xparking** → Stop  

The robot processes live camera feeds, detects traffic markers with **99%+ accuracy**, and provides navigation commands for safe and intelligent autonomous operation.  

---

## 🎯 Key Features  
- 📊 **Comprehensive EDA** → Dataset exploration and visualization  
- 🖼️ **Advanced Preprocessing** → Image augmentation and optimization pipelines  
- 🧠 **YOLO Training** → Custom YOLOv11 model training for traffic marker detection  
- ⚡ **Real-time Detection** → Live camera inference with sub-100ms response times  
- 🤖 **Robotics Integration** → Direct navigation command output for autonomous systems  
- 🏆 **Competition-Ready** → Optimized for WRO performance standards  

---

## 🏗️ System Architecture
The system follows a clear workflow from image capture to robot movement:

📷 Camera
   ↓
🧠 YOLOv11 (Traffic marker detection & classification)
   ↓
🛑 Decision Logic
   - greenbox → Move Left
   - redbox → Move Right
   - xparking → Stop

   ↓
🤖 Robot Control
   Raspberry Pi → Motor Drivers → Robot Movement

## 📂 Repository Structure

```
computer-vision-project-robot-vision/
├── data.yaml                    # YOLO dataset configuration
├── requirements.txt             # Python dependencies
├── test.py                     # Test script for YOLO inference
├── README.md                   # Project documentation
├── .gitignore                  # Git ignored files
│
├── eda/                        # Exploratory Data Analysis notebooks
│   └── data_exploration.ipynb
│
├── models/                     # Model training notebooks & scripts
│   ├── __init__.py
│   └── model_yolo.ipynb
│
├── preprocessing/              # Data preprocessing & augmentation
│   ├── data_augmentation.ipynb
│   └── image_preprocessing.ipynb
│
└── .git/                       # Git version control
    ├── branches: main, EDA, models, hardware-integration, data-preprocessing
    └── logs, hooks, objects, refs...
```


## 📊 Dataset Details  

- **Source**: [Roboflow WRO Round 2 Dataset](https://universe.roboflow.com/traffic-sign-3jedo/wro-round-2)  
- **Total Images**: 11,048  
- **Classes**: `greenbox`, `redbox`, `xparking`  
- **Split**:  
  - 🟩 Train → 82% (9,039 images)  
  - 🟨 Validation → 11% (1,256 images)  
  - 🟦 Test → 7% (753 images)  

### 🔄 Augmentations Applied  
- Horizontal & Vertical Flip  
- 90° Rotations (all directions)  
- Random Crop & Zoom (0–20%)  
- Rotation (±15°)  
- Saturation, Brightness, Exposure Adjustments  
- Blur & Noise Injection  

---

## 🧠 Model Training  

- **Model Type**: YOLOv11 Object Detection (Fast)  
- **Checkpoint**: COCOn  
- **Training Platform**: Roboflow  
- **Baseline**: Local YOLO model (not used for final evaluation)  
- **Final Model**: Deployed with Roboflow-trained weights  

🔗 **Model Link on Roboflow**: [WRO Detection Model](https://universe.roboflow.com/danish-cq5li/wro-detection-47xs2)  

### 📈 Model Performance (Test Set)  

| Metric        | Score   |  
|---------------|---------|  
| mAP@50        | **99.0%** |  
| Precision     | **99.9%** |  
| Recall        | **98.9%** |  

#### Performance by Class  
| Class     | AP@50 | Notes |  
|-----------|-------|-------|  
| greenbox  | 100%  | Excellent detection |  
| redbox    | 100%  | Excellent detection |  
| xparking  | 99%   | Most false negatives (missed ~9 objects) |  

---

## 📉 Evaluation Visualizations  

### Confusion Matrix  
The confusion matrix shows near-perfect classification for `greenbox` and `redbox`, with a few false negatives for `xparking`.  

![Confusion Matrix](visuals/confuson_matrix.png)  

---

### Vector Analysis  
The vector analysis clusters samples by feature similarity, showing most predictions with F1-scores close to **1.0**.  
This highlights strong consistency across classes with some clusters averaging slightly lower.  

![Vector Analysis](visuals/vector_analysis.png)  

---

## ⚙️ Installation & Usage  

### 🔧 Requirements Installation  
Make sure Python is installed, then install dependencies:  

```bash
pip install -r requirements.txt
```

### ▶️ Run Inference with Test Script
```bash
python test.py
```

### 📷 Real-Time Detection with Camera

Edit test.py to connect your camera feed and run:

```bash
python test.py --camera
```

---

## 📦 Requirements

The following dependencies are required to run the project:

```
ultralytics>=8.0.0
opencv-python
Pillow
numpy
matplotlib
seaborn
pandas
pyyaml
torch
torchvision

