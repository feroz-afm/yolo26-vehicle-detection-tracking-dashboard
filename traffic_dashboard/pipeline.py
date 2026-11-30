"""Detect, track and count vehicles in a video and write the dashboard output."""
import csv
from contextlib import ExitStack
from pathlib import Path

import numpy as np

from .analytics import FrameStats, RunningStats, TrackMemory
from .config import Settings
from .dashboard import make_dashboard
from .drawing import draw_detection, draw_summary
from .video_io import create_writer, open_video


def iter_detections(result, classes):
    """Yield (class_name, (x1, y1, x2, y2), conf, track_id) for boxes of the target classes."""
    if result.boxes is None:
        return
    for box in result.boxes:
        cls_id = int(box.cls[0])
        if cls_id not in classes:
            continue
        xyxy = tuple(int(v) for v in box.xyxy[0])
        track_id = int(box.id[0]) if box.id is not None else None
        yield classes[cls_id], xyxy, float(box.conf[0]), track_id


def process_frame(frame, result, settings, tracks, running):
    """Annotate one frame and return (combined_image, FrameStats)."""
    h, w = frame.shape[:2]
    stats = FrameStats()
    for class_name, box, conf, track_id in iter_detections(result, settings.classes):
        tracks.add(class_name, track_id)
        stats.add(class_name, box, w * h)
        draw_detection(frame, box, class_name, conf, track_id)
    running.update(stats.live_count)
    frame = draw_summary(frame, stats.live_count, len(tracks), stats.class_counts)
    dash = make_dashboard(settings.panel_width, h, stats.live_count, running.peak,
                          stats.class_counts, stats.size_counts, running.history)
    return np.hstack((frame, dash)), stats
