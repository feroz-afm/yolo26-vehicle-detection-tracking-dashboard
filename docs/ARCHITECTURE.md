# Architecture

## Processing pipeline

```mermaid
flowchart LR
    A[Traffic video] --> B[Read frame<br/>OpenCV]
    B --> C[YOLO26 detection<br/>COCO pretrained]
    C --> D[ByteTrack<br/>persistent IDs]
    D --> E[Filter classes<br/>car · motorcycle · bus · truck]
    E --> F[Per-frame stats<br/>class + size counts]
    F --> G[Draw boxes, IDs<br/>and summary overlay]
    F --> H[Analytics dashboard<br/>line + bar charts]
    G --> I[Stack frame + dashboard]
    H --> I
    I --> J[Output MP4]
    F -.-> K[Optional CSV log]
```

Each frame goes through these steps:

1. **Detection.** `model.track(...)` runs YOLO26 on the frame. The confidence threshold is 0.25 and the NMS IoU is 0.50.
2. **Tracking.** With `persist=True`, ByteTrack links boxes across frames and gives each object a stable ID.
3. **Filtering.** Only COCO classes 2 (car), 3 (motorcycle), 5 (bus) and 7 (truck) are kept.
4. **Statistics.** For each kept box, the code updates:
   - the live count,
   - the class count,
   - the size category,
   - the set of unique `(class, track ID)` pairs.
5. **Rendering.** The boxes, labels and the "Detection Summary" panel are drawn on the frame. A 420 px dashboard is drawn next to it.
6. **Output.** The frame and dashboard are joined side by side with `np.hstack` and written to an MP4 file. The output is 1920 + 420 = 2340 px wide for 1080p input.

## Code layout

| Module | Responsibility |
|---|---|
| `traffic_dashboard/config.py` | Target classes, colours, size thresholds, `Settings` dataclass |
| `traffic_dashboard/analytics.py` | `get_size_category`, `FrameStats`, `TrackMemory`, `RunningStats` |
| `traffic_dashboard/drawing.py` | Text, bounding boxes and labels, the detection summary overlay |
| `traffic_dashboard/dashboard.py` | The analytics panel: live chart, class bars, size bars |
| `traffic_dashboard/video_io.py` | Opening the input video and creating the output writer |
| `traffic_dashboard/pipeline.py` | `process_frame` and `process_video`, which tie everything together |
| `run.py` | Command-line interface |

The rendering code is a direct refactor of the Kaggle notebook. Tests in the repository compare the two, and the
dashboard is pixel-identical to the notebook version.
