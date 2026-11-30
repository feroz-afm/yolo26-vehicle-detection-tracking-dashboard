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


@dataclass
class FrameStats:
    """Counts for the vehicles visible in one frame."""
    live_count: int = 0
    class_counts: dict = field(default_factory=lambda: defaultdict(int))
    size_counts: dict = field(default_factory=lambda: defaultdict(int))

    def add(self, class_name, box, frame_area):
        x1, y1, x2, y2 = box
        area = max(0, x2 - x1) * max(0, y2 - y1)
        self.live_count += 1
        self.class_counts[class_name] += 1
        self.size_counts[get_size_category(area, frame_area)] += 1
