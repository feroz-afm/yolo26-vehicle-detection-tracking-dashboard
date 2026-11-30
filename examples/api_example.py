"""Use the package from Python and print the traffic summary.

Run from the repository root:
    python examples/api_example.py path/to/traffic.mp4
"""
import sys

from traffic_dashboard.config import Settings
from traffic_dashboard.pipeline import process_video

if __name__ == "__main__":
    source = sys.argv[1] if len(sys.argv) > 1 else "traffic.mp4"
    settings = Settings(model="yolo26n.pt", conf=0.25)
    summary = process_video(source, "outputs/example_output.mp4", settings, csv_path="outputs/example_counts.csv")

    print(f"Frames processed : {summary['frames']}")
    print(f"Peak vehicles    : {summary['peak_live']}")
    print(f"Unique vehicles  : {summary['unique_tracks']}")
    for cls, n in sorted(summary["unique_by_class"].items()):
        print(f"  {cls:<10} {n}")
