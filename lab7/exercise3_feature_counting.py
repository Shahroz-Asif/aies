import cv2
import numpy as np
import os

image_path = os.path.join(os.path.dirname(__file__), 'input.jpg')
frame = cv2.imread(image_path)

if frame is None:
    print("Error: Could not load input.jpg")
    exit()

print("Counting detected features in image...")

gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
blurred = cv2.GaussianBlur(gray, (5, 5), 0)
edges = cv2.Canny(blurred, 50, 150)

contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

orb = cv2.ORB_create()
keypoints = orb.detect(gray, None)

frame_with_features = cv2.drawKeypoints(frame, keypoints, None, color=(0, 255, 0))

cv2.putText(frame_with_features, f'Contours: {len(contours)}', (10, 30), 
            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 0, 0), 2)
cv2.putText(frame_with_features, f'Keypoints: {len(keypoints)}', (10, 60), 
            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

cv2.imwrite('lab7/feature_counting_output.png', frame_with_features)
print(f"Contours detected: {len(contours)}")
print(f"ORB keypoints detected: {len(keypoints)}")
print("Output saved to lab7/feature_counting_output.png")
