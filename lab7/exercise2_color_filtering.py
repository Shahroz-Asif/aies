import cv2
import numpy as np
import os

image_path = os.path.join(os.path.dirname(__file__), 'input.jpg')
frame = cv2.imread(image_path)

if frame is None:
    print("Error: Could not load input.jpg")
    exit()

print("Detecting red objects using HSV color filtering...")

hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

lower_red1 = np.array([0, 100, 100])
upper_red1 = np.array([10, 255, 255])
lower_red2 = np.array([160, 100, 100])
upper_red2 = np.array([180, 255, 255])

mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
mask2 = cv2.inRange(hsv, lower_red2, upper_red2)
mask = cv2.bitwise_or(mask1, mask2)

result = cv2.bitwise_and(frame, frame, mask=mask)

contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
red_objects = 0
for contour in contours:
    if cv2.contourArea(contour) > 500:
        x, y, w, h = cv2.boundingRect(contour)
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
        red_objects += 1

cv2.putText(frame, f'Red objects: {red_objects}', (10, 30), 
            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

cv2.imwrite('lab7/color_filter_output.png', frame)
cv2.imwrite('lab7/red_mask.png', mask)
print(f"Red objects detected: {red_objects}")
print("Output saved to lab7/color_filter_output.png and lab7/red_mask.png")
