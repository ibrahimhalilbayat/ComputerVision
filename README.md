# Computer Vision
 
![ROS 2](https://img.shields.io/badge/ROS%202-Jazzy-22314E)
![Python](https://img.shields.io/badge/Python-3.12-3776AB)
![OpenCV](https://img.shields.io/badge/OpenCV-4.9-5C3EE8)
![Platform](https://img.shields.io/badge/Windows-10-0078D6)
 
My computer vision learning notebook in code. Every project here is something I built while learning, and most of them have a matching article in my **Learn With Me** series on Medium, including the errors I hit along the way.
 
I'm learning in public, so expect honest notes about what worked, what broke, and what I'd do differently.
 
## Projects
 
| # | Project | What it does | Stack | Article |
|---|---------|--------------|-------|---------|
| 01 | [Human detection with ROS 2](01_Human_Detection_with_ROS2/) | Detects people from a webcam and announces `human detected` / `no human` on a ROS 2 topic | ROS 2 Jazzy, OpenCV (HOG + SVM), Python | [Learn With Me 6](https://medium.com/@ibrahimhalilbayat) <!-- TODO: replace with the direct link after publishing --> |
 
More projects will be added as I go.
 
## Articles
 
These posts document the setup and the projects in this repository:
 
- [Learn With Me 5: Installing ROS 2 Jazzy on Windows 10, The Guide I Wish I Had (Including Every Error I Hit)](https://medium.com/@ibrahimhalilbayat/learn-with-me-5-installing-ros-2-jazzy-on-windows-10-the-guide-i-wish-i-had-including-every-error-ba2ea2ccf91f)
- [Learn With Me 6: Detecting Humans with ROS 2 and OpenCV on Windows 10](https://medium.com/@ibrahimhalilbayat/learn-with-me-6-detecting-humans-with-ros-2-and-opencv-on-windows-10-ec11471cf567?sharedUserId=ibrahimhalilbayat)
 
All my articles are on my [Medium profile](https://medium.com/@ibrahimhalilbayat).
 
## Repository structure
 
```
ComputerVision/
├── README.md
├── .gitignore
├── tools/
│   └── ros2_env.bat              # launcher: clean PATH + ROS 2 environment
└── 01_Human_Detection_with_ROS2/
    ├── README.md
    ├── cam_publisher.py          # camera node: publishes frames
    └── human_detector.py         # detector node: HOG + SVM people detection
```
 
## Environment
 
Everything is developed and tested on this setup:
 
| Component | Version |
|-----------|---------|
| OS | Windows 10 (64-bit) |
| ROS 2 | Jazzy Jalisco (pre-built Windows binary) |
| Dependency manager | [pixi](https://pixi.sh) |
| Python | 3.12 |
| OpenCV | 4.9.0 |
 
The full installation, including every error I ran into and how I fixed it, is in [Learn With Me 5](https://medium.com/@ibrahimhalilbayat/learn-with-me-5-installing-ros-2-jazzy-on-windows-10-the-guide-i-wish-i-had-including-every-error-ba2ea2ccf91f).
 
### Things worth knowing about this setup
 
- **Use the launcher.** On my machine, other software on the `PATH` (Anaconda, engineering tools) caused a `DLL load failed while importing _rclpy_pybind11` error. [`tools/ros2_env.bat`](tools/ros2_env.bat) starts a terminal with a clean `PATH` and the ROS 2 environment active. You don't need to type `pixi shell` afterwards.
- **No `cv_bridge`.** The Windows binary doesn't include it, so the projects convert between OpenCV frames and `sensor_msgs/Image` with numpy.
- **Paths.** The launcher assumes ROS 2 lives in `C:\pixi_ws`. Adjust it if yours is elsewhere.
 
## Quick start
 
1. Install ROS 2 Jazzy with pixi as described in the article above.
2. Copy `tools/ros2_env.bat` to `C:\pixi_ws\` and double-click it to get a ROS 2 terminal.
3. Pick a project from the table above and follow its README.
 
## Project 01: Human detection with ROS 2
 
A camera node publishes frames, a detector node looks for people in them, and the result goes out on a topic.
 
```
[camera node] --/camera/image_raw--> [human detector] --/human_detected--> (next: web page)
```
 
Run each command in its own launcher window:
 
```
python 01-human-detection-ros2\cam_publisher.py
python 01-human-detection-ros2\human_detector.py
ros2 topic echo /human_detected
```
 
Stand in front of the camera and the third terminal prints `data: human detected`. Step away and it prints `data: no human`.
 
**How it detects people:** OpenCV's built-in HOG + SVM people detector (Dalal and Triggs, 2005). It slides a 64×128 window over the image, describes edge directions as a histogram of oriented gradients, and a pre-trained linear SVM decides whether the window contains a person. No model download or training is needed.
 
**Known limits:** it works best on standing people seen head to toe. Sitting, leaning or very close people are harder for it, and it can produce false alarms. It's a learning baseline, not a production detector.
 
## Roadmap
 
- [x] Install ROS 2 Jazzy on Windows 10
- [x] Camera publisher node
- [x] Human detector node (HOG + SVM)
- [ ] Send `human detected` to an HTML page (WebSocket bridge)
- [ ] Replace HOG with a neural network detector (e.g. YOLO)
- [ ] Package the nodes as a proper ROS 2 package with a launch file
- [ ] Record and replay camera data with rosbag
 
## About
 
I'm İbrahim Halil Bayat, an active learner with a great imagination. I write about what I learn in the **Learn With Me** series on [Medium](https://medium.com/@ibrahimhalilbayat).
 
Namarie!
 
