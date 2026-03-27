# Simple Color Tracker (OpenCV)

A quick implementation of real-time object tracking based on color filtering. I built this to experiment with HSV color space masking and bounding box generation.

## How I built it:
* Preprocessing: Switched from BGR to HSV. It’s way more reliable for tracking because it separates color (Hue) from lighting (Value).
* Color Range: I wrote a helper function to calculate the HSV thresholds dynamically so I don't have to hardcode them.
* Bounding Box: Used a mask to isolate pixels and then generated the bbox coordinates to draw the rectangle on the live feed.

## Setup
1. `pip install opencv-python numpy Pillow`
2. Run `python detector.py`

## Current Limitations
* Only tracks one color at a time.
* It's sensitive to background noise (working on a fix with Contours next).
