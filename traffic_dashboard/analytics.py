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


class TrackMemory:
    """Remembers every (class, track id) pair seen so far."""

    def __init__(self):
        self.seen = set()

    def add(self, class_name, track_id):
        if track_id is not None:
            self.seen.add((class_name, track_id))

    def __len__(self):
        return len(self.seen)

    def per_class(self):
        counts = defaultdict(int)
        for class_name, _ in self.seen:
            counts[class_name] += 1
        return dict(counts)


class RunningStats:
    """Live-count history (for the line chart) and the peak count."""

    def __init__(self, history_length=80):
        self.history = deque(maxlen=history_length)
        self.peak = 0

    def update(self, live_count):
        self.history.append(live_count)
        self.peak = max(self.peak, live_count)
