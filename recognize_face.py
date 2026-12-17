import cv2
import face_recognition
import csv
from datetime import datetime

# Load known face
known_image = face_recognition.load_image_file("images/Ashwini.jpg")
known_encoding = face_recognition.face_encodings(known_image)[0]

known_name = "Ashwini"

cap = cv2.VideoCapture(0)

attendance_marked = False

while True:
    ret, frame = cap.read()

    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    face_locations = face_recognition.face_locations(rgb_frame)
    face_encodings = face_recognition.face_encodings(
        rgb_frame, face_locations
    )

    for face_encoding, face_location in zip(
        face_encodings, face_locations
    ):

        matches = face_recognition.compare_faces(
            [known_encoding], face_encoding
        )

        if True in matches:

            top, right, bottom, left = face_location

            cv2.rectangle(
                frame,
                (left, top),
                (right, bottom),
                (0, 255, 0),
                2
            )

            cv2.putText(
                frame,
                known_name,
                (left, top - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )

            if not attendance_marked:

                now = datetime.now()

                date = now.strftime("%Y-%m-%d")
                time = now.strftime("%H:%M:%S")

                with open(
                    "attendance/attendance.csv",
                    "a",
                    newline=""
                ) as file:

                    writer = csv.writer(file)

                    writer.writerow(
                        [known_name, date, time]
                    )

                print("Attendance Marked!")

                attendance_marked = True

    cv2.imshow("Attendance System", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()