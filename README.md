<div align="center">

# 🚗 YOLO26 Vehicle Detection, Tracking & Analytics Dashboard

**Real-time traffic video analytics: detect and track cars, motorcycles, buses and trucks with YOLO26 and
ByteTrack, then render a live analytics dashboard beside the video.**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![YOLO26](https://img.shields.io/badge/YOLO26-Ultralytics-111F68)
![ByteTrack](https://img.shields.io/badge/Tracker-ByteTrack-orange)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?logo=opencv&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?logo=pytorch&logoColor=white)
![Kaggle](https://img.shields.io/badge/Kaggle-Notebook-20BEFF?logo=kaggle&logoColor=white)
![CI](https://github.com/feroz-afm/yolo26-vehicle-detection-tracking-dashboard/actions/workflows/ci.yml/badge.svg)
![License](https://img.shields.io/badge/License-MIT-green)

</div>

![YOLO26 vehicle analytics dashboard output](assets/demo_output.jpg)

<p align="center"><i>Output frame: tracked vehicles with IDs, a detection summary (top-left) and the analytics dashboard (right).</i></p>

## 📌 Overview

This project turns an ordinary road video into a traffic-monitoring view. Every frame is processed in four steps:

1. **YOLO26** detects vehicles.
2. **ByteTrack** gives each vehicle a stable ID across frames.
3. The vehicles are counted by class and by apparent size.
4. A **side-by-side analytics dashboard** is drawn and the result is saved as a new MP4.

It started as a [Kaggle notebook](https://www.kaggle.com/code/ferozahmedds/yolo26-traffic-vehicle-detection-and-counting-dash)
and is now also a small, tested Python package with a command-line interface.

## ✨ Features

| | |
|---|---|
| 🎯 **Detection** | YOLO26 (COCO pretrained): car, motorcycle, bus, truck |
| 🔁 **Tracking** | ByteTrack with persistent IDs (`car ID:12`) |
| 🔢 **Counting** | Live count, peak count, unique tracks, per-class counts |
| 📏 **Size analysis** | Small / medium / large by share of the frame area |
| 📊 **Dashboard** | Live line chart, class bar chart and size bar chart beside the video |
| 🎬 **Output** | Annotated MP4 (video + dashboard) and an optional per-frame CSV |
| ⚙️ **Configurable** | Model size, thresholds, tracker and panel width through CLI flags or YAML |
| ✅ **Tested** | Unit tests and GitHub Actions CI |

## 🧠 How It Works

```mermaid
flowchart LR
    A[🎥 Traffic video] --> B[YOLO26<br/>detection]
    B --> C[ByteTrack<br/>IDs]
    C --> D[Keep vehicle classes<br/>2 · 3 · 5 · 7]
    D --> E[Count by class<br/>and size]
    E --> F[Boxes + summary<br/>overlay]
    E --> G[Analytics<br/>dashboard]
    F --> H[🎬 Output MP4]
    G --> H
    E -.-> I[📄 CSV log]
```

**Why YOLO26?**
- It uses a dual-head design for native NMS-free end-to-end inference, and removes DFL entirely, which gives a lighter head.
- This makes it fast enough to run frame by frame on long videos, even with the nano model.

**Why ByteTrack?**
- It matches high-confidence detections first, then low-confidence ones.
- So vehicles keep the same ID when they are partly hidden.

More detail: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)

## 📊 The Dashboard

<table>
<tr>
<td width="28%"><img src="assets/dashboard_panel.jpg" alt="Analytics dashboard panel"></td>
<td>

**Detection Summary** (top-left of the video)
- **Live Objects**: vehicles in the current frame
- **Unique Tracks**: distinct vehicle IDs seen so far
- **Car / Motorcycle / Bus / Truck**: per-class counts in the current frame

**Analytics Dashboard** (right panel)
- **Live / Peak**: the current count and the highest count so far
- **Total Objects per Frame**: line chart of the last 80 frames
- **Vehicle Count by Class**: 🟥 car · 🟩 motorcycle · 🟦 bus · 🟨 truck
- **Object Counts by Size Category**: small < 1.5 % · medium < 6 % · large ≥ 6 % of the frame area

</td>
</tr>
</table>

Full guide: [docs/DASHBOARD.md](docs/DASHBOARD.md)

## ⚙️ Installation

```bash
git clone https://github.com/feroz-afm/yolo26-vehicle-detection-tracking-dashboard.git
cd yolo26-vehicle-detection-tracking-dashboard
pip install -r requirements.txt
```

**Requirements:**
- Python 3.10+
- A CUDA GPU is recommended. CPU works but is slower.
- The YOLO26 weights (`yolo26n.pt`) download automatically on the first run.

## 🚀 Usage

### Command line
```bash
# Basic run: writes outputs/dashboard_output.mp4
python run.py --source traffic.mp4

# Save per-frame counts as well
python run.py --source traffic.mp4 --output outputs/result.mp4 --csv outputs/counts.csv

# Larger model, stricter threshold, first GPU
python run.py --source traffic.mp4 --model yolo26s.pt --conf 0.35 --device 0

# Use a YAML config and the tunable ByteTrack settings
python run.py --source traffic.mp4 --config configs/default.yaml --tracker configs/bytetrack.yaml
```

At the end the run prints a summary:
```text
Done: {'frames': ..., 'fps': ..., 'peak_live': ..., 'unique_tracks': ..., 'unique_by_class': {'car': ..., 'truck': ...}, 'output': 'outputs/dashboard_output.mp4'}
```

### Python API
```python
from traffic_dashboard.config import Settings
from traffic_dashboard.pipeline import process_video

summary = process_video("traffic.mp4", "outputs/result.mp4", Settings(conf=0.3), csv_path="outputs/counts.csv")
```

### Kaggle notebook
Open [`notebooks/yolo26-traffic-vehicle-detection-and-counting-dash.ipynb`](notebooks/yolo26-traffic-vehicle-detection-and-counting-dash.ipynb)
or the [live Kaggle version](https://www.kaggle.com/code/ferozahmedds/yolo26-traffic-vehicle-detection-and-counting-dash).
Turn on a GPU and attach the `ferozahmedds/vehicle-object-tracking-dataset` dataset.

## 🛠️ Configuration

| Setting | Default | Description |
|---|---|---|
| `--model` | `yolo26n.pt` | YOLO26 weights (`n`, `s`, `m`, `l`, `x`) |
| `--tracker` | `bytetrack.yaml` | Tracker config (`configs/bytetrack.yaml` to tune) |
| `--conf` | `0.25` | Detection confidence threshold |
| `--iou` | `0.50` | NMS IoU threshold |
| `--panel-width` | `420` | Dashboard width in pixels |
| `--device` | auto | `0` for GPU, `cpu` for CPU |
| `--csv` | off | Per-frame counts file |

All options are described in [docs/CONFIGURATION.md](docs/CONFIGURATION.md).

## 🗂️ Project Structure

```
yolo26-vehicle-detection-tracking-dashboard/
├── traffic_dashboard/          # Python package
│   ├── config.py               # classes, colours, size thresholds, Settings
│   ├── analytics.py            # size categories, frame stats, track memory
│   ├── drawing.py              # boxes, labels, detection summary overlay
│   ├── dashboard.py            # analytics panel (line + bar charts)
│   ├── video_io.py             # video reader / writer
│   └── pipeline.py             # process_frame, process_video
├── run.py                      # command-line interface
├── configs/
│   ├── default.yaml            # default settings
│   └── bytetrack.yaml          # tunable tracker parameters
├── notebooks/                  # original Kaggle notebook
├── tests/                      # pytest unit tests
├── docs/                       # architecture, dashboard, configuration, results
├── assets/                     # screenshots
├── .github/workflows/ci.yml    # lint + tests on every push
├── requirements.txt
├── pyproject.toml
├── CITATION.cff
├── CONTRIBUTING.md
├── CHANGELOG.md
└── LICENSE
```

## 📈 Results

| Item | Value |
|---|---|
| Input | 1920×1080 highway video, about 11,500 frames |
| Model | YOLO26n (COCO pretrained, 5.3 MB) |
| Tracker | ByteTrack (conf 0.25, IoU 0.50) |
| Hardware | NVIDIA Tesla P100 16 GB (Kaggle) |
| Output | 2340×1080 MP4 (video + 420 px dashboard) |

In the sample frame above:
- 7 vehicles are live: 6 cars and 1 truck.
- The peak is 8.
- 27 unique tracks have been seen so far.
- Most vehicles are "small" because the camera is mounted high above the road.

### Limitations
- No ground-truth labels, so there is **no quantitative tracking evaluation** (MOTA / IDF1).
- Class bars show **per-frame** counts. Unique tracks are cumulative but can be inflated by ID switches.
- COCO has no *van* class, so vans appear as **truck**. Local vehicles such as CNG or rickshaws need fine-tuning.
- Size categories measure **apparent** size, which depends on camera distance and angle.

Details: [docs/RESULTS.md](docs/RESULTS.md)

## 🗺️ Roadmap
- [ ] Line-crossing counter (in / out per direction)
- [ ] Speed estimation with perspective calibration
- [ ] Fine-tuned model for Bangladeshi traffic (CNG, rickshaw, easy-bike)
- [ ] Webcam / RTSP live input and a Streamlit web dashboard
- [ ] MOT benchmark evaluation (MOTA, IDF1)

## 🙏 Acknowledgements
- [Ultralytics YOLO26](https://docs.ultralytics.com/models/yolo26/) (G. Jocher et al., *Ultralytics YOLO26: Unified Real-Time End-to-End Vision Models*, [arXiv:2606.03748](https://arxiv.org/abs/2606.03748))
- [ByteTrack](https://github.com/FoundationVision/ByteTrack) (Y. Zhang et al., *ByteTrack: Multi-Object Tracking by Associating Every Detection Box*, ECCV 2022, [arXiv:2110.06864](https://arxiv.org/abs/2110.06864))
- [OpenCV](https://opencv.org/), and Kaggle for the free GPU

## 📜 License
[MIT](LICENSE). If you use this project, please cite it with [CITATION.cff](CITATION.cff).

## 👤 Author
**Md Feroz Ahmed** · AI Engineer & Researcher · CSE, Pundra University of Science & Technology
[GitHub](https://github.com/feroz-afm) · [Kaggle](https://www.kaggle.com/ferozahmedds) · [Portfolio](https://feroz-portfolio-h82y.vercel.app)

⭐ If this project helped you, please give it a star!
