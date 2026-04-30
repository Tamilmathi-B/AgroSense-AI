import cv2
import numpy as np

face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
cap = cv2.VideoCapture(0)

tank = 100
battery = 100

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.resize(frame, (640,480))

    # ---------- HUMAN DETECTION ----------
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    human_count = len(faces)
    human_detected = human_count > 0

    for (x,y,w,h) in faces:
        cv2.rectangle(frame,(x,y),(x+w,y+h),(0,0,255),2)

    # Human message
    if human_count == 1:
        human_msg = "1 HUMAN DETECTED"
    elif human_count == 2:
        human_msg = "2 HUMANS DETECTED"
    elif human_count >= 3:
        human_msg = "MORE HUMANS DETECTED"
    else:
        human_msg = ""

    # ---------- PLANT DETECTION ----------
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    lower_green = np.array([35, 40, 40])
    upper_green = np.array([85, 255, 255])
    mask = cv2.inRange(hsv, lower_green, upper_green)

    kernel = np.ones((5,5),np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)

    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    plant_count = 0
    for cnt in contours:
        area = cv2.contourArea(cnt)
        if area > 800:
            plant_count += 1
            x,y,w,h = cv2.boundingRect(cnt)
            cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,0),2)

    # ---------- DECISION LOGIC ----------
    if human_detected:
        spray = "STOP"
        nozzles = 0
        status = human_msg + " - SPRAY BLOCKED"
    elif plant_count == 0:
        spray = "NO CROP"
        nozzles = 0
        status = "NO CROPS / LEAVES FOUND"
    elif plant_count <= 2:
        spray = "LOW"
        nozzles = 1
        status = "LIGHT SPRAY"
    elif plant_count <= 5:
        spray = "MEDIUM"
        nozzles = 2
        status = "NORMAL SPRAY"
    else:
        spray = "HIGH"
        nozzles = 3
        status = "HEAVY SPRAY"

    # ---------- TANK & BATTERY ----------
    if nozzles > 0 and not human_detected:
        tank -= 0.05
        battery -= 0.02

    tank = max(tank,0)
    battery = max(battery,0)

    # ---------- DISPLAY ----------
    cv2.putText(frame,f"Plants: {plant_count}",(10,30),cv2.FONT_HERSHEY_SIMPLEX,0.8,(0,255,0),2)
    cv2.putText(frame,f"Spray: {spray}",(10,70),cv2.FONT_HERSHEY_SIMPLEX,0.8,(0,255,255),2)
    cv2.putText(frame,f"Nozzles: {nozzles}",(10,110),cv2.FONT_HERSHEY_SIMPLEX,0.8,(255,255,0),2)
    cv2.putText(frame,f"Tank: {int(tank)}%",(10,150),cv2.FONT_HERSHEY_SIMPLEX,0.8,(255,0,0),2)
    cv2.putText(frame,f"Battery: {int(battery)}%",(10,190),cv2.FONT_HERSHEY_SIMPLEX,0.8,(0,0,255),2)
    cv2.putText(frame,status,(10,230),cv2.FONT_HERSHEY_SIMPLEX,0.7,(255,255,255),2)

    cv2.imshow("AgroSense AI", frame)
    cv2.imshow("Plant Mask", mask)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()