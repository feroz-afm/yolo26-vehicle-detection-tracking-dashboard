# Configuration

Settings can be passed as command-line flags or in a YAML file (see [`configs/default.yaml`](../configs/default.yaml)).
If both are given, the command-line flags win.

| Setting | Flag | Default | Notes |
|---|---|---|---|
| model | `--model` | `yolo26n.pt` | `yolo26s/m/l/x.pt` are more accurate but slower |
| tracker | `--tracker` | `bytetrack.yaml` | Use `configs/bytetrack.yaml` to tune it, or `botsort.yaml` |
| conf | `--conf` | `0.25` | Raise it to reduce false positives, lower it to catch small or distant vehicles |
| iou | `--iou` | `0.50` | NMS overlap threshold. It has little effect with YOLO26 because its head is NMS-free (end-to-end) |
| panel_width | `--panel-width` | `420` | Width of the dashboard in pixels |
| history_length | (YAML only) | `80` | Number of frames in the live line chart |
| device | `--device` | auto | `0` for the first GPU, `cpu` for CPU |
| source | `--source` | none | Input video (required) |
| output | `--output` | `outputs/dashboard_output.mp4` | Combined output video |
| csv | `--csv` | off | Per-frame counts log |

## CSV columns
`frame, live, car, motorcycle, bus, truck, small, medium, large, unique_tracks`

One row is written per frame. Use it to plot traffic over time or to compare different settings.

## Tuning ByteTrack
Edit [`configs/bytetrack.yaml`](../configs/bytetrack.yaml) and pass it with `--tracker configs/bytetrack.yaml`.
- Increase `track_buffer` to keep IDs through longer occlusions, so fewer IDs switch.
- Increase `new_track_thresh` to start fewer short, noisy tracks.

## Input resolution
The dashboard layout uses fixed pixel positions and is designed for videos that are **720p or taller**
(the reference run used 1920×1080).
