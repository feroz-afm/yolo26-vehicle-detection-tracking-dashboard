# Results and Limitations

## Reference run (Kaggle)
| Item | Value |
|---|---|
| Input | `Vehicle Dataset Sample 1.mp4` (Kaggle dataset `ferozahmedds/vehicle-object-tracking-dataset`), 1920×1080 |
| Frames processed | about 11,500 |
| Model | YOLO26n (COCO pretrained, 5.3 MB, no fine-tuning) |
| Tracker | ByteTrack, conf 0.25, IoU 0.50 |
| Hardware | NVIDIA Tesla P100 16 GB, PyTorch 2.6 (CUDA 12.4), Ultralytics, Python 3.12 |
| Output | `yolo26_same_dashboard_output.mp4`, 2340×1080, same FPS as the input |

![Output frame](../assets/demo_output.jpg)

**What the frame above shows:**
- 7 vehicles are live: 6 cars and 1 truck.
- The peak so far is 8 vehicles in one frame.
- 27 unique tracks have been seen.
- Six of the seven boxes are "small" because the camera is high above the road.

## Observations
- Cars on a highway are detected reliably, even when they are small and far away, with the nano model.
- ByteTrack keeps IDs stable while vehicles move through the frame.
- Vans are labelled **truck**, because COCO has no "van" class.

## Limitations
- **No quantitative evaluation.** The video has no ground-truth labels, so precision, recall, MOTA and IDF1 are
  not reported.
- **Per-frame counts, not totals.** The class bars count vehicles in the current frame. Unique tracks give a
  cumulative number, but ID switches after occlusion can inflate it.
- **Pretrained classes only.** Local vehicle types such as CNG, rickshaw and easy-bike are not in COCO and would
  need a fine-tuned model.
- **Apparent size.** Size categories depend on camera distance and angle, not real vehicle size.

## Future work
- Line-crossing counter (in/out per direction) for true traffic volume
- Speed estimation using perspective calibration
- Fine-tuning on Bangladeshi traffic classes
- Evaluation on a labelled MOT benchmark (for example UA-DETRAC) with MOTA and IDF1
- Live webcam / RTSP input and a Streamlit web dashboard
