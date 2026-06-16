# Hand Tracking

![Hand Tracking Demo](https://img.shields.io/badge/Python-3.8%2B-blue.svg)
![OpenCV](https://img.shields.io/badge/OpenCV-4.x-green.svg)
![MediaPipe](https://img.shields.io/badge/MediaPipe-0.10.x-orange.svg)

A real-time hand tracking program using OpenCV and MediaPipe, supporting simultaneous tracking of up to 2 hands with automatic left/right hand detection and visualization.

## Features

- **Real-time Hand Tracking**: Detect and track 21 hand landmarks in real-time
- **Dual Hand Support**: Track up to 2 hands simultaneously
- **Left/Right Hand Detection**: Automatically distinguish between left and right hands
- **Visualization**: Color-coded hand landmarks (Cyan for left, Yellow for right)
- **Mirror Flip**: Mirror flip for natural user experience
- **Stable Performance**: Robust tracking even when hands move out of detection area

## Requirements

- Python 3.8+
- OpenCV 4.x
- MediaPipe 0.10.x

## Installation

```bash
# Install dependencies
pip install opencv-python mediapipe
```

## Usage

```bash
# Run the program
python hand_tracking.py
```

### Controls

- Press `q` key to exit the program
- The program will automatically download the hand tracking model on first run (approx. 15MB)

## Project Structure

```
Hand_Tracking/
├── hand_tracking.py    # Main program file
├── .gitignore          # Git ignore configuration
├── README.md           # English documentation
└── README_CN.md        # Chinese documentation
```

## License

MIT License

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Acknowledgments

- [MediaPipe](https://mediapipe.dev/) - Google's open-source framework for building multimodal applied ML pipelines
- [OpenCV](https://opencv.org/) - Open-source computer vision library
