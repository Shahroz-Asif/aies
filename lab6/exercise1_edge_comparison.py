import cv2
import numpy as np
import os

image = cv2.imread(os.path.join(os.path.dirname(__file__), 'input.jpg'), cv2.IMREAD_GRAYSCALE)

sobel_x = cv2.Sobel(image, cv2.CV_64F, 1, 0, ksize=3)
sobel_y = cv2.Sobel(image, cv2.CV_64F, 0, 1, ksize=3)
sobel = np.sqrt(sobel_x**2 + sobel_y**2)
sobel = np.uint8(sobel / sobel.max() * 255)

prewitt_x = cv2.filter2D(image, -1, np.array([[-1, 0, 1], [-1, 0, 1], [-1, 0, 1]]))
prewitt_y = cv2.filter2D(image, -1, np.array([[-1, -1, -1], [0, 0, 0], [1, 1, 1]]))
prewitt = np.sqrt(prewitt_x**2 + prewitt_y**2)
prewitt = np.uint8(prewitt / prewitt.max() * 255)

canny = cv2.Canny(image, 50, 150)

cv2.imwrite('lab6/sobel_edges.png', sobel)
cv2.imwrite('lab6/prewitt_edges.png', prewitt)
cv2.imwrite('lab6/canny_edges.png', canny)

print("Sobel edge pixels:", np.sum(sobel > 128))
print("Prewitt edge pixels:", np.sum(prewitt > 128))
print("Canny edge pixels:", np.sum(canny > 0))
print("Images saved to lab6 folder")
