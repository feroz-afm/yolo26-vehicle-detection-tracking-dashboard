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


def process_video(source, output, settings=None, csv_path=None, model=None, log_every=50):
    """Run the full pipeline. Returns a summary dict."""
    settings = settings or Settings()
    if model is None:
        from ultralytics import YOLO
        model = YOLO(settings.model)

    cap, fps, w, h, total = open_video(source)
    writer = create_writer(output, fps, w + settings.panel_width, h)
    tracks, running = TrackMemory(), RunningStats(settings.history_length)

    frame_no = 0
    with ExitStack() as stack:
        stack.callback(cap.release)
        stack.callback(writer.release)
        log = None
        if csv_path:
            Path(csv_path).parent.mkdir(parents=True, exist_ok=True)
            log = csv.writer(stack.enter_context(open(csv_path, "w", newline="")))
            log.writerow(["frame", "live", "car", "motorcycle", "bus", "truck",
                          "small", "medium", "large", "unique_tracks"])
        while True:
            ok, frame = cap.read()
            if not ok:
                break
            frame_no += 1
            result = model.track(source=frame, persist=True, tracker=settings.tracker, conf=settings.conf,
                                 iou=settings.iou, device=settings.device, verbose=False)[0]
            combined, stats = process_frame(frame, result, settings, tracks, running)
            writer.write(combined)
            if log:
                c, s = stats.class_counts, stats.size_counts
                log.writerow([frame_no, stats.live_count, c["car"], c["motorcycle"], c["bus"], c["truck"],
                              s["small"], s["medium"], s["large"], len(tracks)])
            if log_every and frame_no % log_every == 0:
                print(f"Processed {frame_no}/{total or '?'} frames...")

    summary = {"frames": frame_no, "fps": fps, "peak_live": running.peak,
               "unique_tracks": len(tracks), "unique_by_class": tracks.per_class(), "output": str(output)}
    print("Done:", summary)
    return summary
