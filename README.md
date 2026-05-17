# 🎯 Real-Time Face Tracker — ROS2 + OpenCV

A zero-latency face tracking ROS2 node built with OpenCV, designed as a foundation for responsive human-machine interaction.

![Face Tracker Demo](assets/demo.gif)

---

## 📌 Overview

This project implements a real-time face detection and tracking pipeline inside ROS2 Humble. Instead of using standard ROS2 camera drivers (which caused severe frame-rate drops due to network serialization overhead), the node reads directly from the hardware webcam stream — eliminating the latency loop entirely.

Face detection is powered by **Haar Cascades** combined with **CLAHE** (Contrast Limited Adaptive Histogram Equalization) for robust performance in varying lighting conditions.

---

## ✨ Features

- ⚡ Real-time face detection at ~25 FPS
- 🎯 Bounding box + center point tracking
- 🌗 CLAHE contrast enhancement for low-light robustness
- 📡 Publishes face position as JSON on `/face_position` topic
- 🔌 Direct hardware capture — no ROS camera driver overhead

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| ROS2 Humble | Robot middleware & node management |
| OpenCV 4.x | Computer vision & face detection |
| Haar Cascades | Lightweight face detection algorithm |
| CLAHE | Dynamic contrast enhancement |
| Python 3.10 | Node implementation |

---

## 📦 Installation

### Prerequisites
- Ubuntu 22.04
- ROS2 Humble
- Python 3.10
- OpenCV (`pip3 install opencv-python`)

### Build

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/face_tracker.git ~/ros2_ws/src/face_tracker

# Build the package
cd ~/ros2_ws
colcon build --packages-select face_tracker

# Source the workspace
source install/setup.bash
```

---

## 🚀 Usage

```bash
ros2 run face_tracker face_tracker_node
```

A window will open showing your webcam feed with:
- 🟩 **Green rectangle** — bounding box around detected face
- 🔴 **Red dot** — center point of the face
- 📍 **Coordinates** — displayed above the bounding box

Press **Q** to quit.

---

## 📡 ROS2 Topic

| Topic | Type | Description |
|-------|------|-------------|
| `/face_position` | `std_msgs/String` | JSON with face center & size |

**Example message:**
```json
{"x": 320, "y": 240, "w": 150, "h": 150}
```

---

## 🧠 How It Works

Webcam Hardware
↓
Direct Capture (cv2.VideoCapture)
↓
Grayscale Conversion
↓
CLAHE Contrast Enhancement
↓
Haar Cascade Detection
↓
Bounding Box Drawing
↓
Publish to /face_position topic

---

## 🔮 Future Work

- [ ] Switch to DNN-based detection (more accurate)
- [ ] Add head pose estimation
- [ ] Integrate with servo motors for physical camera tracking
- [ ] Support multiple face tracking
- [ ] Add a ROS2 launch file

---

## 👤 Author

**Parsa Yadollahi**
- GitHub: [@PYF07](https://github.com/PYF07)

---

## 📄 License

This project is licensed under the MIT License.
