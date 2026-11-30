# Reading the Dashboard

![Analytics dashboard](../assets/dashboard_panel.jpg)

## Detection Summary (top-left of the video)
| Line | Meaning |
|---|---|
| **Live Objects** | Vehicles detected in the current frame |
| **Unique Tracks** | Total distinct `(class, track ID)` pairs seen since the start of the video |
| **Car / Motorcycle / Bus / Truck** | Vehicles of each class in the current frame |

Every box is labelled `class ID:<n>`. The ID numbers are not consecutive. ByteTrack gives an ID to every
detection it sees, including people and other objects, and those are later filtered out.

## Analytics Dashboard (right panel)
| Panel | What it shows |
|---|---|
| **Live / Peak** | Current vehicle count, and the highest count in any single frame so far |
| **Total Objects per Frame** | Line chart of the live count over the last 80 frames, scaled to the window maximum |
| **Vehicle Count by Class** | Bars for car (red), motorcycle (green), bus (blue) and truck (yellow) in the current frame |
| **Object Counts by Size Category** | Bars for small (magenta), medium (orange) and large (yellow) boxes in the current frame |

## Size categories
A box is grouped by how much of the frame it covers:

| Category | Box area / frame area |
|---|---|
| small | < 1.5 % |
| medium | 1.5 % – 6 % |
| large | ≥ 6 % |

This measures apparent size on screen, not real vehicle size. A car close to the camera can be "large", while
a truck far away can be "small".

## Colours (BGR in code)
| Class | Colour |
|---|---|
| car | red `(0, 0, 255)` |
| motorcycle | green `(0, 255, 0)` |
| bus | blue `(255, 0, 0)` |
| truck | yellow `(0, 255, 255)` |
