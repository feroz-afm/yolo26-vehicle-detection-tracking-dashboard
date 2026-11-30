import numpy as np

from traffic_dashboard.analytics import RunningStats, TrackMemory
from traffic_dashboard.config import Settings
from traffic_dashboard.pipeline import process_frame


class Box:
    def __init__(self, cls, xyxy, conf, tid):
        self.cls = np.array([cls])
        self.xyxy = np.array([xyxy])
        self.conf = np.array([conf])
        self.id = None if tid is None else np.array([tid])


class Result:
    def __init__(self, boxes):
        self.boxes = boxes


def test_process_frame_filters_non_vehicle_classes():
    frame = np.zeros((720, 1280, 3), np.uint8)
    result = Result([Box(2, [10, 10, 60, 60], 0.9, 1), Box(0, [100, 100, 150, 200], 0.9, 2),
                     Box(7, [300, 300, 700, 600], 0.8, 3)])
    combined, stats = process_frame(frame, result, Settings(), TrackMemory(), RunningStats())
    assert combined.shape == (720, 1280 + 420, 3)
    assert stats.live_count == 2                      # person (class 0) ignored
    assert dict(stats.class_counts) == {"car": 1, "truck": 1}


def test_process_frame_without_boxes():
    frame = np.zeros((720, 1280, 3), np.uint8)
    combined, stats = process_frame(frame, Result(None), Settings(), TrackMemory(), RunningStats())
    assert stats.live_count == 0
    assert combined.shape[1] == 1700
