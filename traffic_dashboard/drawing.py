"""Drawing helpers for boxes, labels and the detection summary overlay."""
import cv2

from .config import CLASS_COLORS

WHITE = (255, 255, 255)


def draw_text(img, text, pos, color=WHITE, scale=0.6, thickness=2):
    cv2.putText(img, text, pos, cv2.FONT_HERSHEY_SIMPLEX, scale, color, thickness, cv2.LINE_AA)
