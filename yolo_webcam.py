import cv2
from ultralytics import YOLO
import numpy as np
import tkinter as tk
from tkinter import messagebox
import threading
import mediapipe as mp

# ================= YOLO MODEL =================
model_path = 'yolov8_saved_model.pt'
model = YOLO(model_path)
model.names[67] = "Cell Phone"


# ================= MEDIAPIPE =================
mp_face = mp.solutions.face_mesh
face_mesh = mp_face.FaceMesh(refine_landmarks=True)

LEFT_EYE = [33, 160, 158, 133, 153, 144]
RIGHT_EYE = [362, 385, 387, 263, 373, 380]


# ================= GLOBALS =================
previous_x = None
previous_height = None
head_orientation = "Straight"
phone_detected = False
alert_shown = False

# ================= ALERT =================
def show_alert():
    root = tk.Tk()
    root.withdraw()
    messagebox.showinfo("Alert", "Cell Phone Detected! Your exam will be terminated.")
    root.destroy()


# ================= EYE FUNCTION =================
def eye_aspect_ratio(eye):
    A = np.linalg.norm(eye[1] - eye[5])
    B = np.linalg.norm(eye[2] - eye[4])
    C = np.linalg.norm(eye[0] - eye[3])
    return (A + B) / (2.0 * C)

# ================= MAIN FUNCTION =================
def live_webcam_detection():
    global previous_x, previous_height, head_orientation, phone_detected, alert_shown

    cam = cv2.VideoCapture(0)
    look_away_count = 0
    look_away_threshold = 10

    print("Press 'q' to exit")

    while cam.isOpened():
        ret, frame = cam.read()
        if not ret:
            break

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # ================= FACE MESH =================
        result = face_mesh.process(rgb)
        eye_status = "Open"

        if result.multi_face_landmarks:
            for face_landmarks in result.multi_face_landmarks:
                h, w, _ = frame.shape
                mesh = np.array([(p.x * w, p.y * h) for p in face_landmarks.landmark])

                left_eye = mesh[LEFT_EYE]
                right_eye = mesh[RIGHT_EYE]

                ear = (eye_aspect_ratio(left_eye) + eye_aspect_ratio(right_eye)) / 2

                if ear < 0.20:
                    eye_status = "Closed"
                    cv2.putText(frame, "⚠️ EYES CLOSED!", (10, 140),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

        # ================= YOLO =================
        results = model.predict(rgb, stream=True, conf=0.5)
        current_look_away = False

        for result in results:
            for box in result.boxes:
                class_id = int(box.cls[0])
                confidence = float(box.conf[0])
                x1, y1, x2, y2 = map(int, box.xyxy[0])

                # PERSON
                if class_id == 0:
                    current_x = (x1 + x2) // 2
                    current_height = y2 - y1

                    head_movement = "Straight"

                    if previous_x is not None:
                        x_movement = current_x - previous_x
                        if abs(x_movement) > 25:
                            head_movement = "Right" if x_movement > 0 else "Left"
                            current_look_away = True

                    if previous_height is not None:
                        height_change = current_height - previous_height
                        if abs(height_change) > 20:
                            head_movement = "Down" if height_change < 0 else "Up"
                            current_look_away = True

                    previous_x = current_x
                    previous_height = current_height

                    head_orientation = head_movement

                    cv2.putText(frame, f"Head: {head_movement}", (x1, y1 - 20),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 0), 2)

                # PHONE
                if class_id == 67:
                    phone_detected = True
                    cv2.putText(frame, "⚠️ PHONE DETECTED!", (10, 50),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)

                    if not alert_shown:
                        alert_shown = True
                        threading.Thread(target=show_alert, daemon=True).start()

        # ================= BEHAVIOR LOGIC =================
        if eye_status == "Closed":
            alert = "Eyes Closed"

        elif current_look_away:
            look_away_count += 1
            if look_away_count > look_away_threshold:
                alert = "Looking Away"
                cv2.putText(frame, "⚠️ LOOK STRAIGHT!", (10, 110),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
        else:
            look_away_count = max(0, look_away_count - 1)
            alert = "Monitoring"

        if phone_detected:
            alert = "Phone Detected"

        # ================= STATUS =================
        cv2.putText(frame, f"Status: {alert}", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6,
                    (0, 0, 255) if alert != "Monitoring" else (0, 255, 0), 2)

        cv2.imshow("AI Proctoring System", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cam.release()
    cv2.destroyAllWindows()