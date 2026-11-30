"""Drawing helpers for boxes, labels and the detection summary overlay."""
import cv2

from .config import CLASS_COLORS

WHITE = (255, 255, 255)


def draw_text(img, text, pos, color=WHITE, scale=0.6, thickness=2):
    cv2.putText(img, text, pos, cv2.FONT_HERSHEY_SIMPLEX, scale, color, thickness, cv2.LINE_AA)


def draw_detection(frame, box, class_name, conf, track_id=None):
    """Draw a coloured box with a filled label: 'car ID:12' or 'car 0.87' when untracked."""
    x1, y1, x2, y2 = box
    color = CLASS_COLORS[class_name]
    cv2.rectangle(frame, (x1, y1), (x2, y2), color, 3)
    label = f"{class_name} ID:{track_id}" if track_id is not None else f"{class_name} {conf:.2f}"
    label_w = max(130, len(label) * 10)
    cv2.rectangle(frame, (x1, max(0, y1 - 28)), (x1 + label_w, y1), color, -1)
    draw_text(frame, label, (x1 + 5, y1 - 8), WHITE, 0.48, 1)


def draw_summary(frame, live_count, unique_tracks, class_counts):
    """Semi-transparent 'Detection Summary' box in the top-left corner. Returns the new frame."""
    overlay = frame.copy()
    cv2.rectangle(overlay, (10, 10), (340, 205), (0, 0, 0), -1)
    frame = cv2.addWeighted(overlay, 0.52, frame, 0.48, 0)
    draw_text(frame, "Detection Summary", (20, 38), WHITE, 0.72, 2)
    draw_text(frame, f"Live Objects: {live_count}", (20, 72), (0, 255, 255), 0.68, 2)
    draw_text(frame, f"Unique Tracks: {unique_tracks}", (20, 103), WHITE, 0.62, 2)
    draw_text(frame, f"Car: {class_counts.get('car', 0)}", (20, 132), CLASS_COLORS["car"], 0.58, 2)
    draw_text(frame, f"Motorcycle: {class_counts.get('motorcycle', 0)}", (20, 157), CLASS_COLORS["motorcycle"], 0.58, 2)
    draw_text(frame, f"Bus: {class_counts.get('bus', 0)}", (20, 182), CLASS_COLORS["bus"], 0.58, 2)
    draw_text(frame, f"Truck: {class_counts.get('truck', 0)}", (170, 182), CLASS_COLORS["truck"], 0.58, 2)
    return frame
