import cv2
import time
from modules.face_detection import detect_faces
from modules.eye_tracking import detect_eye_direction
from modules.object_detection import detect_objects
from modules.logger import log_event, get_event_count

cap = cv2.VideoCapture(0)

# ⏱️ Cooldown timers
last_eye_log_time = 0
last_phone_log_time = 0
cooldown = 3  # seconds

while True:
    ret, frame = cap.read()

    if not ret:
        break

    current_time = time.time()

    # 👤 FACE DETECTION
    faces = detect_faces(frame)

    # 📱 OBJECT DETECTION
    objects = detect_objects(frame)

    if "cell phone" in objects:
        cv2.putText(frame, "PHONE DETECTED!", (30, 100),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 3)

        if current_time - last_phone_log_time > cooldown:
            log_event("Phone detected")
            last_phone_log_time = current_time
            
    if objects.count("person") > 1:
        cv2.putText(frame, "MULTIPLE PEOPLE DETECTED!", (30, 200),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 3)

    # 👀 EYE TRACKING
    direction = detect_eye_direction(frame)

    if direction != "Looking Center":
        cv2.putText(frame, "SUSPICIOUS: Looking Away!", (30, 150),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

        if current_time - last_eye_log_time > cooldown:
            log_event("Looking away")
            last_eye_log_time = current_time

    # 🟩 Draw face boxes
    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)

    # 👀 Show eye direction
    cv2.putText(frame, direction, (30, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)

    cv2.imshow("AI Proctoring System", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

# 📊 FINAL REPORT OUTPUT
print("Total suspicious events:", get_event_count())