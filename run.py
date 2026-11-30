"""Command-line entry point.

Examples:
    python run.py --source traffic.mp4
    python run.py --source traffic.mp4 --output outputs/result.mp4 --csv outputs/counts.csv
    python run.py --source traffic.mp4 --model yolo26s.pt --conf 0.3 --device 0
    python run.py --source traffic.mp4 --config configs/default.yaml
"""
import argparse
from dataclasses import fields

import yaml

from traffic_dashboard.config import Settings
from traffic_dashboard.pipeline import process_video


def build_settings(args):
    values = {}
    if args.config:
        with open(args.config, encoding="utf-8") as f:
            values.update(yaml.safe_load(f) or {})
    for name in ("model", "tracker", "conf", "iou", "panel_width", "device"):
        v = getattr(args, name)
        if v is not None:
            values[name] = v
    allowed = {f.name for f in fields(Settings)}
    unknown = set(values) - allowed - {"source", "output", "csv"}
    if unknown:
        raise SystemExit(f"Unknown config keys: {', '.join(sorted(unknown))}")
    return Settings(**{k: v for k, v in values.items() if k in allowed}), values


def main():
    ap = argparse.ArgumentParser(description="YOLO26 vehicle detection, tracking and analytics dashboard")
    ap.add_argument("--source", help="input video file")
    ap.add_argument("--output", help="output video (default: outputs/dashboard_output.mp4)")
    ap.add_argument("--csv", help="optional per-frame counts CSV")
    ap.add_argument("--config", help="YAML file with default settings")
    ap.add_argument("--model", help="YOLO26 weights, e.g. yolo26n.pt (default) or yolo26s.pt")
    ap.add_argument("--tracker", help="bytetrack.yaml (default) or botsort.yaml / a custom tracker YAML")
    ap.add_argument("--conf", type=float, help="confidence threshold (default 0.25)")
    ap.add_argument("--iou", type=float, help="NMS IoU threshold (default 0.50)")
    ap.add_argument("--panel-width", dest="panel_width", type=int, help="dashboard width in pixels (default 420)")
    ap.add_argument("--device", help="cuda device id such as 0, or cpu")
    args = ap.parse_args()

    settings, values = build_settings(args)
    source = args.source or values.get("source")
    if not source:
        ap.error("--source is required (or set 'source' in the config file)")
    output = args.output or values.get("output") or "outputs/dashboard_output.mp4"
    process_video(source, output, settings, csv_path=args.csv or values.get("csv"))


if __name__ == "__main__":
    main()
