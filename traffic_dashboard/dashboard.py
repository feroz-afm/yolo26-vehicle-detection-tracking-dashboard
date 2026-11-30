"""The analytics side panel: live line chart, class bar chart and size bar chart."""
from itertools import pairwise

import cv2
import numpy as np

from .config import CLASS_COLORS, SIZE_COLORS
from .drawing import draw_text

BG = (20, 8, 25)
HEADER = (35, 15, 45)
WHITE = (240, 240, 240)
YELLOW = (0, 255, 255)
GREEN = (0, 255, 0)


def _header(dash, panel_w):
    cv2.rectangle(dash, (0, 0), (panel_w, 45), HEADER, -1)
    draw_text(dash, "Analytics Dashboard", (70, 30), WHITE, 0.75, 2)


def _live_chart(dash, panel_w, live_count, peak_count, history, y0=60, y1=250):
    cv2.rectangle(dash, (15, y0), (panel_w - 15, y1), (35, 18, 40), -1)
    draw_text(dash, f"Live: {live_count}", (30, y0 + 30), GREEN, 0.6, 2)
    draw_text(dash, f"Peak: {peak_count}", (panel_w - 150, y0 + 30), GREEN, 0.6, 2)
    draw_text(dash, "Total Objects per Frame", (30, y0 + 65), WHITE, 0.55, 2)
    hist = list(history)
    if len(hist) < 2:
        return
    cx0, cy0, cx1, cy1 = 30, y0 + 85, panel_w - 30, y1 - 20
    max_val = max(max(hist), 1)
    pts = [(int(cx0 + i * (cx1 - cx0) / (len(hist) - 1)), int(cy1 - v * (cy1 - cy0) / max_val))
           for i, v in enumerate(hist)]
    for a, b in pairwise(pts):
        cv2.line(dash, a, b, YELLOW, 2)


def _bar_chart(dash, title, labels, values, colors, y0, y1, bar_w, gap, start_x, max_h, label_len=None,
               value_dx=16, label_dx=-2, title_scale=0.58, label_scale=0.42, label_dy=10, base_offset=35):
    cv2.rectangle(dash, (15, y0), (dash.shape[1] - 15, y1), (30, 12, 35), -1)
    draw_text(dash, title, (30, y0 + 32), WHITE, title_scale, 2)
    max_val = max(max(values), 1)
    base_y = y1 - base_offset
    for i, (name, val) in enumerate(zip(labels, values, strict=True)):
        x = start_x + i * (bar_w + gap)
        y_bar = base_y - int(val / max_val * max_h)
        cv2.rectangle(dash, (x, y_bar), (x + bar_w, base_y), colors[name], -1)
        draw_text(dash, str(val), (x + value_dx, y_bar - 8), WHITE, 0.45, 1)
        text = name[:label_len] if label_len else name
        draw_text(dash, text, (x + label_dx, y1 - label_dy), colors[name], label_scale, 1)


def make_dashboard(panel_w, frame_h, live_count, peak_count, class_counts, size_counts, history):
    """Return a (frame_h, panel_w, 3) BGR image with the three dashboard panels."""
    dash = np.zeros((frame_h, panel_w, 3), dtype=np.uint8)
    dash[:] = BG
    _header(dash, panel_w)
    _live_chart(dash, panel_w, live_count, peak_count, history)

    classes = ["car", "motorcycle", "bus", "truck"]
    _bar_chart(dash, "Vehicle Count by Class", classes, [class_counts.get(c, 0) for c in classes],
               CLASS_COLORS, y0=270, y1=470, bar_w=52, gap=35, start_x=35, max_h=90, label_len=6)

    sizes = ["small", "medium", "large"]
    _bar_chart(dash, "Object Counts by Size Category", sizes, [size_counts.get(s, 0) for s in sizes],
               SIZE_COLORS, y0=490, y1=frame_h - 20, bar_w=78, gap=45, start_x=50, max_h=125,
               value_dx=28, label_dx=5, title_scale=0.55, label_scale=0.45, label_dy=12, base_offset=40)
    return dash
