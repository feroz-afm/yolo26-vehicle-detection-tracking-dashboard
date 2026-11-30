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
