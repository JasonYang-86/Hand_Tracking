# Hand Tracking 手部追踪

![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)
![OpenCV](https://img.shields.io/badge/OpenCV-4.x-green.svg)
![MediaPipe](https://img.shields.io/badge/MediaPipe-0.10.x-orange.svg)

🌐 **语言 / Language**: [English](README.md) | [中文](README_CN.md)

基于 OpenCV 和 MediaPipe 的实时手部追踪程序，支持同时追踪两只手，自动区分左右手并可视化显示。

## 功能特性

- **实时手部追踪**: 实时检测并追踪21个手部骨骼关键点
- **双手支持**: 同时追踪最多2只手
- **左右手检测**: 自动区分左手和右手
- **可视化显示**: 彩色编码的手部关键点（左手青色，右手黄色）
- **镜像翻转**: 镜像翻转显示，操作自然
- **稳定性能**: 即使手离开检测区域也能稳定运行

## 环境要求

- Python 3.8+
- OpenCV 4.x
- MediaPipe 0.10.x

## 安装

```bash
# 安装依赖
pip install opencv-python mediapipe
```

## 使用方法

```bash
# 运行程序
python hand_tracking.py
```

### 操作说明

- 按 `q` 键退出程序
- 首次运行会自动下载手部追踪模型（约15MB）

## 项目结构

```
Hand_Tracking/
├── hand_tracking.py    # 主程序文件
├── .gitignore          # Git 忽略配置
├── README.md           # 英文文档
└── README_CN.md        # 中文文档
```

## 许可证

MIT License

## 贡献

欢迎贡献代码！欢迎提交 Pull Request。

## 致谢

- [MediaPipe](https://mediapipe.dev/) - Google 的开源多模态机器学习管道框架
- [OpenCV](https://opencv.org/) - 开源计算机视觉库
