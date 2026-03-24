import cv2
import numpy as np
from tensorflow.keras.models import load_model
import pygame

# Load model
model = load_model("models/drowsiness_model.h5")

# Load alarm
pygame.mixer.init()
pygame.mixer.music.load("assets/alarm.wav")

# Start webcam
cap = cv2.VideoCapture(0)

closed_counter = 0

while True:
    ret, frame = cap.read()
    
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Resize (simple approach)
    eye = cv2.resize(gray, (24, 24))
    eye = eye / 255.0
    eye = eye.reshape(1, 24, 24, 1)

    prediction = model.predict(eye)

    if prediction[0][0] > prediction[0][1]:
        status = "CLOSED 😴"
        closed_counter += 1
    else:
        status = "OPEN 👀"
        closed_counter = 0

    # If eyes closed for long → alarm
    if closed_counter > 20:
      if not alarm_on:
         pygame.mixer.music.play()
         alarm_on = True
    else:
         alarm_on = False
         pygame.mixer.music.stop()
    # Display
    cv2.putText(frame, status, (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

    cv2.imshow("Driver Monitor", frame)

    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()