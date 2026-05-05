from ultralytics import YOLO

# Load pre-trained YOLO model
model = YOLO("yolov8n.pt")

def detect_objects(frame):
    results = model(frame)

    detected_objects = []

    for r in results:
        for box in r.boxes:
            cls = int(box.cls[0])
            label = model.names[cls]

            detected_objects.append(label)

    return detected_objects