# 01 · Human Detection with ROS 2
 
Detect people from a webcam with ROS 2 Jazzy and OpenCV on Windows 10. A camera node publishes frames, a detector node looks for people in them, and the result goes out on a ROS 2 topic as `human detected` or `no human`.
 
```
[cam_publisher] --/camera/image_raw--> [human_detector] --/human_detected--> (next: web page)
```
 
This project is part of my **Learn With Me** series on Medium:
 
- [Learn With Me 5: Installing ROS 2 Jazzy on Windows 10](https://medium.com/@ibrahimhalilbayat/learn-with-me-5-installing-ros-2-jazzy-on-windows-10-the-guide-i-wish-i-had-including-every-error-ba2ea2ccf91f) (set up the environment first)
- [Learn With Me 6: Detecting Humans with ROS 2 and OpenCV on Windows 10](https://medium.com/@ibrahimhalilbayat/learn-with-me-6-detecting-humans-with-ros-2-and-opencv-on-windows-10-ec11471cf567?sharedUserId=ibrahimhalilbayat) 
 
## What's in this folder
 
| File | What it does |
|------|--------------|
| `cam_publisher.py` | Reads frames from your webcam with OpenCV and publishes them to `/camera/image_raw` (`sensor_msgs/Image`, about 30 FPS) |
| `human_detector.py` | Subscribes to `/camera/image_raw`, detects people with OpenCV's HOG + SVM detector, shows the video with green boxes, and publishes `human detected` / `no human` to `/human_detected` (`std_msgs/String`) |
 
The detector publishes only when the state **changes**, so listeners don't get the same message thirty times a second.
 
## Requirements
 
- Windows 10 (64-bit)
- ROS 2 **Jazzy**, installed as described in [Learn With Me 5](https://medium.com/@ibrahimhalilbayat/learn-with-me-5-installing-ros-2-jazzy-on-windows-10-the-guide-i-wish-i-had-including-every-error-ba2ea2ccf91f)
- Python 3.12 and OpenCV 4.9 (both come with the pixi environment from that guide)
- A webcam
- The ROS 2 launcher, [`tools/ros2_env.bat`](../tools/ros2_env.bat) from this repository, copied to `C:\pixi_ws\`
 
No extra packages are needed. `cv_bridge` is not used because it isn't available in the Windows binary. The nodes convert images with numpy instead.
 
## Download
 
### Option 1: Clone with Git (recommended)
 
Open a **normal** terminal (cmd or PowerShell), not the ROS 2 launcher. The launcher strips the `PATH`, so `git` won't be found there.
 
```
cd C:\ros2_projects
git clone https://github.com/ibrahimhalilbayat/ComputerVision.git
cd ComputerVision\01_Human_Detection_with_ROS2
```
 
If you don't have Git, install it from [git-scm.com](https://git-scm.com/download/win) and open a new terminal afterwards.
 
### Option 2: Download as a ZIP
 
1. Go to the [repository page](https://github.com/ibrahimhalilbayat/ComputerVision).
2. Click the green **Code** button, then **Download ZIP**.
3. Extract it, for example to `C:\ros2_projects\ComputerVision`.
 
### Option 3: Just the two files
 
Open `cam_publisher.py` and `human_detector.py` on GitHub, click the **Download raw file** button, and save both into the same folder.
 
## Run
 
You need **three ROS 2 terminals**. Start each one by double-clicking `C:\pixi_ws\ros2_env.bat` (or from a new window). You don't need to type `pixi shell`, because the launcher already activates the environment.
 
**Terminal 1: camera**
 
```
cd /d C:\ros2_projects\ComputerVision\01_Human_Detection_with_ROS2
python cam_publisher.py
```
 
**Terminal 2: detector**
 
```
cd /d C:\ros2_projects\ComputerVision\01_Human_Detection_with_ROS2
python human_detector.py
```
 
A window titled `detector` opens with your video.
 
**Terminal 3: listen to the result**
 
```
ros2 topic echo /human_detected
```
 
Stand in front of the camera. The terminal prints:
 
```
data: human detected
---
```
 
Step out of the frame and it prints `data: no human`. Press `Ctrl+C` in each terminal to stop.
 
Adjust the folder path in the `cd` commands if you put the project somewhere else.
 
### Useful checks while it runs
 
```
ros2 node list
ros2 topic list
ros2 topic hz /camera/image_raw
```
 
`ros2 node list` should show `cam_publisher` and `human_detector`. `ros2 topic hz` shows the real frame rate of the camera.
 
## How it detects people
 
The detector uses OpenCV's built-in **HOG + SVM** people detector (Dalal and Triggs, 2005). There is no neural network, and nothing to download or train.
 
1. A 64×128 pixel window slides across the image.
2. Inside each window, edge directions are collected into histograms (HOG, Histogram of Oriented Gradients).
3. A pre-trained linear SVM decides whether the window contains a person.
4. The image is shrunk step by step so people at different distances are found.
5. Overlapping detections are merged into one box.
 
## Tuning
 
These parameters are in the `detectMultiScale` call in `human_detector.py`:
 
| Parameter | Current | Effect |
|-----------|---------|--------|
| `winStride` | `(8, 8)` | Bigger values are faster but can miss small people |
| `padding` | `(8, 8)` | Extra border around the window, helps near the image edges |
| `scale` | `1.05` | Closer to `1.01` is slower but more thorough |
 
The frame is also resized to 640 pixels wide before detection (`scale = 640 / frame.shape[1]`). A smaller width is faster, a larger one finds smaller people.
 
## Troubleshooting
 
**`Camera not found`**
Close other apps that may be using the camera (Teams, Zoom, browser tabs). Check Windows Settings → Privacy → Camera and allow desktop apps. If you have more than one camera, change the `0` in `cv2.VideoCapture(0, cv2.CAP_DSHOW)` to `1` or `2`.
 
**`DLL load failed while importing _rclpy_pybind11`**
Another program on your `PATH` (Anaconda, engineering software) is conflicting with ROS 2. Open the terminal with `ros2_env.bat` instead of a normal terminal. See Error 7 in [Learn With Me 5](https://medium.com/@ibrahimhalilbayat/learn-with-me-5-installing-ros-2-jazzy-on-windows-10-the-guide-i-wish-i-had-including-every-error-ba2ea2ccf91f).
 
**`'ros2' is not recognized` or `No module named 'rclpy'`**
You are not in a ROS 2 terminal. Start it with `ros2_env.bat`.
 
**`No module named 'cv2'`**
Run `pixi add opencv numpy` in `C:\pixi_ws`, then check that `python -c "import rclpy; print('ok')"` still works.
 
**The detector window opens, but nothing is detected**
Stand about 2 to 3 meters from the camera so your whole body is visible. Sitting, leaning or very close people are harder for this detector. Also check that `ros2 topic list` shows `/camera/image_raw`.
 
**The video is slow or laggy**
Increase `winStride`, for example to `(16, 16)`, or reduce the 640 pixel width.
 
## Known limits
 
HOG + SVM is a learning baseline, not a production detector:
 
- It works best on **standing** people seen head to toe.
- Sitting, leaning or very close people are much harder for it.
- Small people in the frame can be missed because the window size is fixed.
- Upright objects can occasionally cause false alarms.
- It runs on the CPU, so the frame rate depends on your machine.
- Lighting and busy backgrounds affect it more than they would a modern neural network.
 
## What's next
 
- [ ] Send `human detected` to an HTML page (WebSocket bridge)
- [ ] Replace HOG with a neural network detector (e.g. YOLO)
- [ ] Turn the nodes into a proper ROS 2 package with a launch file
- [ ] Record and replay camera data with rosbag
 
---
 
Back to the [main README](../README.md).
 
