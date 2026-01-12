from ultralytics import YOLO
import cv2
import os
import json

INPUT_DIR = "input_images"
OUTPUT_DIR = "output"
LOG_DIR = "logs"
CONFIDENCE_THRESHOLD = 0.5

os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(LOG_DIR, exist_ok=True)

model = YOLO("yolov8n.pt")

for image_name in os.listdir(INPUT_DIR):
    if not image_name.lower().endswith((".jpg", ".jpeg")):
        continue

    image_path = os.path.join(INPUT_DIR, image_name)
    image = cv2.imread(image_path)

    results = model(image)

    detections = []

    for box in results[0].boxes:
        conf = float(box.conf[0])
        if conf < CONFIDENCE_THRESHOLD:
            continue

        cls_id = int(box.cls[0])
        label_name = model.names[cls_id]

        x1, y1, x2, y2 = map(int, box.xyxy[0])

        detections.append({
            "label": "gloved_hand" if "glove" in label_name.lower() else "bare_hand",
            "confidence": round(conf, 2),
            "bbox": [x1, y1, x2, y2]
        })

        cv2.rectangle(image, (x1, y1), (x2, y2), (0, 255, 0), 2)
        cv2.putText(image, label_name, (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

    cv2.imwrite(os.path.join(OUTPUT_DIR, image_name), image)

    with open(os.path.join(LOG_DIR, image_name.replace(".jpg", ".json")), "w") as f:
        json.dump({
            "filename": image_name,
            "detections": detections
        }, f, indent=2)

print("✅ Detection completed. Check output/ and logs/")
