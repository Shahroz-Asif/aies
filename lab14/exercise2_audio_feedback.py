import cv2
import os

face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')

image_path = os.path.join(os.path.dirname(__file__), 'input.jpg')
frame = cv2.imread(image_path)

if frame is None:
    print("Error: Could not load input.jpg")
    exit()

print("Simulating drowsiness detection with audio feedback...")

gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
gray = cv2.equalizeHist(gray)

faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))

drowsy = False
for (x, y, w, h) in faces:
    cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
    
    roi_gray = gray[y:y+h, x:x+w]
    eyes = eye_cascade.detectMultiScale(roi_gray, scaleFactor=1.1, minNeighbors=8)
    
    if len(eyes) < 2:
        drowsy = True
        cv2.putText(frame, 'ALERT: Drowsy!', (x, y-10), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
        print("ALERT: Drowsiness detected! (Eyes not detected)")
        print("Audio feedback would play: 'Wake up!'")
    else:
        cv2.putText(frame, 'Alert', (x, y-10), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
        for (ex, ey, ew, eh) in eyes:
            cv2.rectangle(frame[y:y+h, x:x+w], (ex, ey), (ex+ew, ey+eh), (0, 255, 0), 2)

status = "DROWSY" if drowsy else "ALERT"
color = (0, 0, 255) if drowsy else (0, 255, 0)
cv2.putText(frame, f'Status: {status}', (10, 30), 
            cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)

cv2.imwrite('lab14/audio_feedback_output.png', frame)
print(f"Faces detected: {len(faces)}")
print(f"Drowsiness status: {status}")
print("Output saved to lab14/audio_feedback_output.png")
