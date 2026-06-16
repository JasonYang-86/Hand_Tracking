# Hand Tracking 手部追踪

![Hand Tracking Demo](https://img.shields.io/badge/Python-3.8%2B-blue.svg)
![OpenCV](https://img.shields.io/badge/OpenCV-4.x-green.svg)
![MediaPipe](https://img.shields.io/badge/MediaPipe-0.10.x-orange.svg)

A real-time hand tracking program using OpenCV and MediaPipe, supporting simultaneous tracking of up to 2 hands with automatic left/right hand detection and visualization.

基于 OpenCV 和 MediaPipe 的实时手部追踪程序，支持同时追踪两只手，自动区分左右手并可视化显示。

## Features 功能特性

- **Real-time Hand Tracking**: Detect and track 21 hand landmarks in real-time
- **Dual Hand Support**: Track up to 2 hands simultaneously
- **Left/Right Hand Detection**: Automatically distinguish between left and right hands
- **Visualization**: Color-coded hand landmarks (Cyan for left, Yellow for right)
- **Mirror Flip**: Mirror flip for natural user experience
- **Stable Performance**: Robust tracking even when hands move out of detection area

- **实时手部追踪**: 实时检测并追踪21个手部骨骼关键点
- **双手支持**: 同时追踪最多2只手
- **左右手检测**: 自动区分左手和右手
- **可视化显示**: 彩色编码的手部关键点（左手青色，右手黄色）
- **镜像翻转**: 镜像翻转显示，操作自然
- **稳定性能**: 即使手离开检测区域也能稳定运行

## Requirements 环境要求

- Python 3.8+
- OpenCV 4.x
- MediaPipe 0.10.x

## Installation 安装

```bash
# Install dependencies
pip install opencv-python mediapipe
```

## Usage 使用方法

```bash
# Run the program
python hand_tracking.py
```

### Controls 操作说明

- Press `q` key to exit the program
- The program will automatically download the hand tracking model on first run (approx. 15MB)

- 按 `q` 键退出程序
- 首次运行会自动下载手部追踪模型（约15MB）

## Project Structure 项目结构

```
Hand_Tracking/
├── hand_tracking.py    # Main program file
├── .gitignore          # Git ignore configuration
└── README.md           # This file
```

## License 许可证

MIT License

## Contributing 贡献

Contributions are welcome! Please feel free to submit a Pull Request.

欢迎贡献代码！欢迎提交 Pull Request。

## Acknowledgments 致谢

- [MediaPipe](https://mediapipe.dev/) - Google's open-source framework for building multimodal applied ML pipelines
- [OpenCV](https://opencv.org/) - Open-source computer vision library
