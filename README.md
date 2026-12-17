# Fruit Image Annotation Project

A beginner data annotation project: bounding box labels for three classes (apple, banana, orange),
made in CVAT, exported in YOLO format and checked with a Python script.

## Folders
- `images/` : your photos
- `labels/` : one `.txt` file per image, same name
- `output/` : images with boxes drawn, for visual review

## Run
    pip install -r requirements.txt
    python check_annotations.py

## Annotation rules
- Draw the box tightly around the visible part of each fruit.
- Label every fruit, including partly hidden ones.
- Skip fruit too blurry to identify.
