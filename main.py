
import cv2
import mediapipe as mp
import numpy as np
import mss
import time
import pydirectinput as pdi
from gestures import is_open_palm, is_fist, is_pointing, is_thumb_up, is_victory

# -------------------------------
# Init MediaPipe Hands
# -------------------------------
mpHands = mp.solutions.hands
hands = mpHands.Hands(max_num_hands=1)
mpDraw = mp.solutions.drawing_utils

# -------------------------------
# Webcam Init
# -------------------------------
cap = cv2.VideoCapture(0)
cap.set(3, 640)
cap.set(4, 480)

# -------------------------------
# Screen Capture Init
# -------------------------------
sct = mss.mss()
monitor = sct.monitors[1]

# -------------------------------
# Track pressed keys
# -------------------------------
keys_pressed = set()

def press_key(key):
    if key not in keys_pressed:
        pdi.keyDown(key)
        keys_pressed.add(key)

def release_key(key):
    if key in keys_pressed:
        pdi.keyUp(key)
        keys_pressed.remove(key)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    imgRGB = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(imgRGB)

    gesture = None

    if results.multi_hand_landmarks:
        lmList = results.multi_hand_landmarks[0].landmark

        # OPEN PALM → W
        if is_open_palm(lmList):
            gesture = "OPEN PALM"
            press_key('w')
        else:
            release_key('w')

        # FIST → F
        if is_fist(lmList):
            gesture = "FIST"
            press_key('f')
        else:
            release_key('f')

        # POINT → D
        if is_pointing(lmList):
            gesture = "POINT"
            press_key('d')
        else:
            release_key('d')

        # THUMB UP → SPACE
        if is_thumb_up(lmList):
            gesture = "THUMB UP"
            press_key('space')
        else:
            release_key('space')

        # VICTORY → E
        if is_victory(lmList):
            gesture = "VICTORY"
            press_key('e')
        else:
            release_key('e')

        mpDraw.draw_landmarks(frame, results.multi_hand_landmarks[0], mpHands.HAND_CONNECTIONS)

    if gesture:
        cv2.putText(frame, f'Gesture: {gesture}', (10, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    # Capture game screen
    screen = np.array(sct.grab(monitor))
    screen = cv2.cvtColor(screen, cv2.COLOR_BGRA2BGR)
    screen = cv2.resize(screen, (640, 480))

    combined = np.hstack((screen, frame))
    cv2.imshow("Hand Gesture Game Controller", combined)

    if cv2.waitKey(1) & 0xFF == 27:
        break

# Cleanup
cap.release()
cv2.destroyAllWindows()

for k in list(keys_pressed):
    release_key(k)
