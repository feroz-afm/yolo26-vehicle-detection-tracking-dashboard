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
