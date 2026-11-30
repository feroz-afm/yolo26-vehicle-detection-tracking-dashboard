import pytest

from traffic_dashboard.analytics import FrameStats, RunningStats, TrackMemory, get_size_category


@pytest.mark.parametrize("ratio,expected", [
    (0.001, "small"), (0.0149, "small"), (0.015, "medium"), (0.059, "medium"), (0.06, "large"), (0.5, "large"),
])
def test_size_category_thresholds(ratio, expected):
    assert get_size_category(ratio * 10_000, 10_000) == expected


def test_frame_stats_counts_class_and_size():
    s = FrameStats()
    frame_area = 1000 * 1000
    s.add("car", (0, 0, 50, 50), frame_area)        # 0.25 %  -> small
    s.add("car", (0, 0, 200, 200), frame_area)      # 4 %     -> medium
    s.add("truck", (0, 0, 400, 400), frame_area)    # 16 %    -> large
    assert s.live_count == 3
    assert dict(s.class_counts) == {"car": 2, "truck": 1}
    assert dict(s.size_counts) == {"small": 1, "medium": 1, "large": 1}


def test_inverted_box_has_zero_area():
    s = FrameStats()
    s.add("bus", (100, 100, 50, 50), 10_000)
    assert s.size_counts["small"] == 1


def test_track_memory_counts_unique_pairs():
    t = TrackMemory()
    for cls, tid in [("car", 1), ("car", 1), ("car", 2), ("truck", 1), ("bus", None)]:
        t.add(cls, tid)
    assert len(t) == 3
    assert t.per_class() == {"car": 2, "truck": 1}


def test_running_stats_peak_and_history_limit():
    r = RunningStats(history_length=3)
    for v in [2, 7, 4, 1]:
        r.update(v)
    assert r.peak == 7
    assert list(r.history) == [7, 4, 1]
