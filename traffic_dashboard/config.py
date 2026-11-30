"""Default settings. Values match the original Kaggle notebook."""
from dataclasses import dataclass, field

# COCO class ids used by the pretrained YOLO26 model
TARGET_CLASSES = {
    2: "car",
    3: "motorcycle",
    5: "bus",
    7: "truck",
}

# BGR colours (OpenCV order)
CLASS_COLORS = {
    "car": (0, 0, 255),          # red
    "motorcycle": (0, 255, 0),   # green
    "bus": (255, 0, 0),          # blue
    "truck": (0, 255, 255),      # yellow
}

SIZE_COLORS = {
    "small": (255, 0, 255),      # magenta
    "medium": (0, 165, 255),     # orange
    "large": (0, 255, 255),      # yellow
}

# A box is "small" below 1.5 % of the frame area, "medium" below 6 %, otherwise "large"
SIZE_THRESHOLDS = (0.015, 0.06)


@dataclass
class Settings:
    model: str = "yolo26n.pt"
    tracker: str = "bytetrack.yaml"
    conf: float = 0.25
    iou: float = 0.50
    panel_width: int = 420
    history_length: int = 80
    device: str | None = None
    classes: dict = field(default_factory=lambda: dict(TARGET_CLASSES))
