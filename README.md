# 🎵 Hand Gesture Volume Control

Control your computer's volume using hand gestures! No more reaching for the keyboard - just use your thumb and index finger in front of your webcam.

## 🚀 What Does It Do?

This project uses your webcam and hand tracking to control your system volume in two different ways:

### Method 1: Distance-Based Control
Adjust volume smoothly by changing the distance between your thumb and index finger:
- **Pinch closer** = Lower volume
- **Spread apart** = Higher volume
- Includes a visual volume bar on screen
- ⚠️ **Note**: May experience lag due to multiple key presses in a loop for precise volume adjustment

### Method 2: Position-Based Control
Simple up/down control based on finger position:
- **Index finger above thumb** = Volume up
- **Index finger below thumb** = Volume down
- ✨ **Recommended**: More responsive with no lag issues

## 🛠️ Installation

### Prerequisites
Make sure you have Python 3.7+ installed on your system.

### Setup
1. Clone this repository:
```bash
git clone <your-repo-url>
cd "Volume control"
```

2. Create a virtual environment:
```bash
python -m venv mediapipe_env
```

3. Activate the virtual environment:
   - **Windows**: `mediapipe_env\Scripts\activate`
   - **Mac/Linux**: `source mediapipe_env/bin/activate`

4. Install required packages:
```bash
pip install opencv-python mediapipe pyautogui numpy
```

## 🎮 How to Use

### Running Method 1 (Distance-Based)
```bash
python method1.py
```
- Hold your hand in front of the camera
- Adjust the distance between your thumb and index finger
- Watch the volume bar change in real-time
- Press 'q' to quit

### Running Method 2 (Position-Based)
```bash
python method2.py
```
- Hold your hand in front of the camera
- Move your index finger above/below your thumb
- Volume adjusts based on relative position
- Press 'q' to quit

## 📦 Dependencies

- **OpenCV (cv2)** - Webcam capture and image processing
- **MediaPipe** - Hand tracking and landmark detection
- **PyAutoGUI** - System volume control via keyboard shortcuts
- **NumPy** - Numerical calculations (Method 1 only)

## ⚙️ Configuration

You can adjust these settings in the code:

**Hand Detection Sensitivity** (in both files):
```python
hands = mp_hands.Hands(
    min_detection_confidence=0.7,  # Adjust 0.0-1.0
    min_tracking_confidence=0.5     # Adjust 0.0-1.0
)
```

**Volume Change Threshold** (method1.py only):
```python
if abs(target_volume - prev_volume) > 5:  # Change this value
```

**Distance Range** (method1.py only):
```python
min_distance = 0.026  # Minimum pinch distance
max_distance = 0.530  # Maximum spread distance
```

## 🎯 Features

- ✅ Real-time hand tracking
- ✅ Smooth volume transitions (Method 1)
- ✅ Visual feedback with landmarks and volume bar
- ✅ Mirror view for natural interaction
- ✅ Two different control methods
- ✅ Works with system volume controls

## 🐛 Troubleshooting

**Camera not working?**
- Make sure no other application is using your webcam
- Try changing the camera index: `cv.VideoCapture(1)` instead of `0`

**Hand detection not accurate?**
- Ensure good lighting
- Keep your hand clearly visible
- Adjust detection confidence values

**Volume not changing?**
- Make sure PyAutoGUI has permission to control your system
- Some systems may require administrator privileges

**Method 1 feeling laggy?**
- This is expected due to the for loop that presses volume keys multiple times
- The lag occurs when making large volume changes (e.g., from 20% to 80%)
- For smoother experience, use Method 2 or make gradual adjustments with Method 1

## 💡 Tips for Best Experience

1. Use **good lighting** for better hand detection
2. Keep your **hand centered** in the frame
3. **Method 1** gives precise volume percentage control but may lag with large changes
4. **Method 2** is better for quick, responsive adjustments without lag
5. Maintain a **steady hand** for smoother results
6. With Method 1, make **gradual movements** to avoid triggering too many key presses at once

## 📝 Project Structure

```
Volume control/
├── mediapipe_env/          # Virtual environment (gitignored)
├── method1.py             # Distance-based volume control
├── method2.py             # Position-based volume control
├── .gitignore            # Git ignore file
└── README.md             # This file
```

## 🤝 Contributing

Feel free to fork this project and add your own gesture controls! Some ideas:
- Mute/unmute with a closed fist
- Play/pause with specific hand poses
- Brightness control with different gestures

## 📄 License

This project is open source and available for anyone to use and modify.
