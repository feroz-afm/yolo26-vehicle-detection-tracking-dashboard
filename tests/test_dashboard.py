from collections import deque

import numpy as np

from traffic_dashboard.dashboard import BG, make_dashboard
from traffic_dashboard.drawing import draw_detection, draw_summary


def test_dashboard_shape_and_background():
    d = make_dashboard(420, 720, 3, 8, {"car": 3}, {"small": 3}, deque([1, 2, 3]))
    assert d.shape == (720, 420, 3)
    assert d.dtype == np.uint8
    assert tuple(d[-5, 5]) == BG


def test_dashboard_handles_empty_counts():
    d = make_dashboard(420, 720, 0, 0, {}, {}, deque())
    assert d.shape == (720, 420, 3)


def test_dashboard_draws_class_bars():
    empty = make_dashboard(420, 720, 0, 0, {}, {}, deque())
    full = make_dashboard(420, 720, 6, 6, {"car": 6, "truck": 1}, {"small": 6}, deque([6, 6]))
    assert (empty != full).any()


def test_detection_and_summary_drawing():
    frame = np.zeros((720, 1280, 3), np.uint8)
    draw_detection(frame, (100, 100, 200, 180), "car", 0.9, track_id=4)
    assert frame[100, 150, 2] == 255          # red box edge (BGR)
    out = draw_summary(frame, 1, 1, {"car": 1})
    assert out.shape == frame.shape
