import cv2
import numpy as np
import os

image_path = os.path.join(os.path.dirname(__file__), 'input.jpg')
frame = cv2.imread(image_path)

if frame is None:
    print("Error: Could not load input.jpg")
    exit()

print("Detecting and drawing contours on image...")

gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
gray = cv2.GaussianBlur(gray, (21, 21), 0)

edges = cv2.Canny(gray, 50, 150)
contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

for contour in contours:
    if cv2.contourArea(contour) > 500:
        cv2.drawContours(frame, [contour], -1, (0, 255, 0), 2)

cv2.putText(frame, f'Contours: {len([c for c in contours if cv2.contourArea(c) > 500])}', 
            (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

cv2.imwrite('lab7/contour_output.png', frame)
print(f"Total contours found (area > 500): {len([c for c in contours if cv2.contourArea(c) > 500])}")
print("Output saved to lab7/contour_output.png")
