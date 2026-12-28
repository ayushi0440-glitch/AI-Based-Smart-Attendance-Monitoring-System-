
import cv2
import os
import numpy as np
from datetime import datetime

detector = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

# Photos se training
names, images, labels = os.listdir("faces"), [], []
for label, name in enumerate(names):
    folder = os.path.join("faces", name)
    for file in os.listdir(folder):
        img = cv2.imread(os.path.join(folder, file), 0)
        images.append(img)
        labels.append(label)

model = cv2.face.LBPHFaceRecognizer_create()
model.train(images, np.array(labels))

def mark(name):
    now = datetime.now()
    today = now.strftime("%d-%m-%Y")
    if os.path.exists("attendance.csv"):
        with open("attendance.csv") as f:
            if any(line.startswith(f"{name},{today},") for line in f):
                return
    with open("attendance.csv", "a") as f:
        f.write(f"{name},{today},{now:%H:%M:%S}\n")

video = cv2.VideoCapture(0)
while True:
    ret, frame = video.read()
    if not ret:
        break
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    for (x, y, w, h) in detector.detectMultiScale(gray, 1.3, 5):
        face = cv2.resize(gray[y:y+h, x:x+w], (200, 200))
        label, distance = model.predict(face)
        name = names[label] if distance < 70 else "Unknown"
        if name != "Unknown":
            mark(name)
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
        cv2.putText(frame, name, (x, y-10),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    cv2.imshow("Attendance", frame)
    if cv2.waitKey(1) == ord('q'):
        break

video.release()
cv2.destroyAllWindows()