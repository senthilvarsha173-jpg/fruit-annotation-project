"""Check YOLO labels, count objects per class and draw the boxes."""
from pathlib import Path
from PIL import Image, ImageDraw

classes = Path("classes.txt").read_text().split()
counts = {name: 0 for name in classes}
problems = []
Path("output").mkdir(exist_ok=True)

for image_path in sorted(Path("images").iterdir()):
    if image_path.suffix.lower() not in (".jpg", ".jpeg", ".png"):
        continue
    label_path = Path("labels") / (image_path.stem + ".txt")
    if not label_path.exists():
        problems.append(f"{image_path.name}: no label file")
        continue

    image = Image.open(image_path).convert("RGB")
    draw = ImageDraw.Draw(image)
    width, height = image.size

    for number, line in enumerate(label_path.read_text().splitlines(), 1):
        try:
            class_id, x, y, w, h = line.split()
            class_id = int(class_id)
            x, y, w, h = float(x), float(y), float(w), float(h)
            if not (0 <= class_id < len(classes)):
                raise ValueError("unknown class")
            if not (0 <= x <= 1 and 0 <= y <= 1 and 0 < w <= 1 and 0 < h <= 1):
                raise ValueError("box values out of range")
        except ValueError as error:
            problems.append(f"{label_path.name} line {number}: {error}")
            continue

        left, top = (x - w / 2) * width, (y - h / 2) * height
        right, bottom = (x + w / 2) * width, (y + h / 2) * height
        draw.rectangle([left, top, right, bottom], outline="red", width=3)
        draw.text((left + 4, top + 4), classes[class_id], fill="red")
        counts[classes[class_id]] += 1

    image.save(Path("output") / image_path.name)

print("Objects per class:", counts)
print("Problems found:", len(problems))
for problem in problems:
    print(" -", problem)
