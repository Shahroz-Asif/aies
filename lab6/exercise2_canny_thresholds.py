import cv2
import numpy as np
import os

image = cv2.imread(os.path.join(os.path.dirname(__file__), 'input.jpg'), cv2.IMREAD_GRAYSCALE)
blurred = cv2.GaussianBlur(image, (5, 5), 0)

thresholds = [(30, 100), (50, 150), (70, 200), (100, 250)]

print("Canny Threshold Comparison:")
for low, high in thresholds:
    edges = cv2.Canny(blurred, low, high)
    edge_count = np.sum(edges > 0)
    filename = f'lab6/canny_{low}_{high}.png'
    cv2.imwrite(filename, edges)
    print(f"Threshold ({low}, {high}): {edge_count} edge pixels")

print("Images saved to lab6 folder")
