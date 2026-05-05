import cv2
import mediapipe as mp

mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh(refine_landmarks=True)

# Eye landmark indices
LEFT_EYE = [33, 160, 158, 133, 153, 144]
RIGHT_EYE = [362, 385, 387, 263, 373, 380]

def detect_eye_direction(frame):
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = face_mesh.process(rgb_frame)

    h, w, _ = frame.shape

    direction = "Center"

    if results.multi_face_landmarks:
        for face_landmarks in results.multi_face_landmarks:
            
            # Get eye points
            left_eye = [face_landmarks.landmark[i] for i in LEFT_EYE]

            # Simple logic: check horizontal movement
            x_coords = [int(p.x * w) for p in left_eye]
            avg_x = sum(x_coords) / len(x_coords)

            if avg_x < w * 0.43:
                direction = "Looking Left"
            elif avg_x > w * 0.57:
                direction = "Looking Right"
            else:
                direction = "Looking Center"

    return direction