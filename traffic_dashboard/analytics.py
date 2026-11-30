"""Per-frame statistics and unique-track memory."""
from collections import defaultdict, deque
from dataclasses import dataclass, field

from .config import SIZE_THRESHOLDS


def get_size_category(box_area, frame_area, thresholds=SIZE_THRESHOLDS):
    """Classify a box as small / medium / large by its share of the frame area."""
    ratio = box_area / frame_area
    if ratio < thresholds[0]:
        return "small"
    if ratio < thresholds[1]:
        return "medium"
    return "large"
