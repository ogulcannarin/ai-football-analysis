# ⚽ AI-Powered Football Analysis and Tracking

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![YOLOv8](https://img.shields.io/badge/AI-YOLOv8-green)
![OpenCV](https://img.shields.io/badge/Computer_Vision-OpenCV-red)
![Status](https://img.shields.io/badge/Status-Prototype-orange)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![YOLOv8](https://img.shields.io/badge/AI-YOLOv8-green)
![OpenCV](https://img.shields.io/badge/Computer_Vision-OpenCV-red)
![Status](https://img.shields.io/badge/Status-Prototype-orange)

This prototype detects and tracks players in recreational or professional football footage. It uses a perspective transform to estimate the distance each player runs.

## Features

- **Player detection** — YOLOv8 detects people in each frame.
- **Tracking** — ByteTrack assigns player IDs and associates detections between frames.
- **Perspective correction** — A homography maps the angled camera view to a top-down 2D pitch plane.
- **Distance estimation** — Motion on the mapped pitch is converted to meters and accumulated per player.
- **Motion trails** — Player tracks are drawn on the video.

## Technology

| Tool | Use |
| --- | --- |
| Python | Main programming language |
| Ultralytics YOLOv8 | Object detection |
| OpenCV | Video processing, drawing, and perspective mapping |
| NumPy | Matrix and array operations |

## Setup

```bash
git clone https://github.com/ogulcannarin/ai-football-analysis.git
cd ai-football-analysis
pip install -r requirements.txt
```

Place the video to analyze in the repository root as `mac.mp4`.

## Run the analysis

1. Run `python koordinat_bulucu.py`. Choose the four corners of a reference rectangle on the pitch, such as the penalty area, in this order: top left, top right, bottom right, bottom left.
2. Copy the coordinates printed in the terminal into `src_points` in `main.py`.
3. Run `python main.py`.

The YOLOv8n model detects the `person` class. ByteTrack associates those detections across frames, and OpenCV's `getPerspectiveTransform` maps them onto the pitch plane before the code converts movement into meters.
