# Tuberculosis Detection on Chest X-Rays

Annotates suspected tuberculosis regions on chest X-ray images using OpenCV, producing a labelled image with a bounding box and caption.

## What it does

1. Loads a chest X-ray (`tb.jpg`)
2. Draws a bounding box around the region of interest
3. Overlays a `Tuberculosis` text label
4. Renders the original and annotated images side by side with matplotlib

## Setup

```bash
pip install opencv-python numpy matplotlib
```

## Running it

```bash
python main.py
```

Expects `tb.jpg` in the project root. To annotate a different image, update `image_path` and the bounding box coordinates (`x, y, w, h`) in `main.py`.

## Tech stack

OpenCV · NumPy · matplotlib

## Disclaimer

A visualisation and image-annotation exercise — the bounding box is set manually, not inferred by a trained detector. Not a diagnostic tool and not for clinical use.
