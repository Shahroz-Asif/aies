import cv2
import numpy as np
import time
import os

face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')

image_path = os.path.join(os.path.dirname(__file__), 'input.jpg')
frame = cv2.imread(image_path)

if frame is None:
    print("Error: Could not load input.jpg")
    exit()

print("Testing inference optimization...")

detection_times = []

for i in range(10):
    small_frame = cv2.resize(frame, (0, 0), fx=0.5, fy=0.5)
    
    gray = cv2.cvtColor(small_frame, cv2.COLOR_BGR2GRAY)
    gray = cv2.equalizeHist(gray)
    
    detect_start = time.time()
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.2, minNeighbors=4, minSize=(20, 20))
    detect_end = time.time()
    
    detection_times.append(detect_end - detect_start)

output_frame = frame.copy()
for (x, y, w, h) in faces:
    x, y, w, h = x*2, y*2, w*2, h*2
    cv2.rectangle(output_frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
    
    roi_gray = gray[y//2:y//2+h//2, x//2:x//2+w//2]
    eyes = eye_cascade.detectMultiScale(roi_gray, scaleFactor=1.1, minNeighbors=4)
    
    for (ex, ey, ew, eh) in eyes:
        ex, ey, ew, eh = ex*2, ey*2, ew*2, eh*2
        cv2.rectangle(output_frame, (x+ex, y+ey), (x+ex+ew, y+ey+eh), (0, 255, 0), 2)

avg_detection_time = np.mean(detection_times) * 1000
fps = 1000 / avg_detection_time if avg_detection_time > 0 else 0

cv2.putText(output_frame, f'Avg Detection: {avg_detection_time:.2f}ms', (10, 30), 
            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
cv2.putText(output_frame, f'Estimated FPS: {fps:.1f}', (10, 60), 
            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

cv2.imwrite('lab14/optimized_inference_output.png', output_frame)
print(f"Average detection time: {avg_detection_time:.2f}ms")
print(f"Estimated FPS: {fps:.1f}")
print("Output saved to lab14/optimized_inference_output.png")
