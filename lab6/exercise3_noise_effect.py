import cv2
import numpy as np
import os

image = cv2.imread(os.path.join(os.path.dirname(__file__), 'input.jpg'), cv2.IMREAD_GRAYSCALE)

noise_types = [
    ('gaussian', lambda img: img + np.random.normal(0, 25, img.shape).astype(np.uint8)),
    ('salt_pepper', lambda img: cv2.add(img, np.random.choice([0, 255], img.shape, p=[0.95, 0.05]).astype(np.uint8)))
]

print("Noise Effect on Edge Detection:")
for noise_name, noise_func in noise_types:
    noisy_image = noise_func(image.copy())
    edges_noisy = cv2.Canny(noisy_image, 50, 150)
    edges_clean = cv2.Canny(image, 50, 150)
    
    cv2.imwrite(f'lab6/noisy_{noise_name}.png', noisy_image)
    cv2.imwrite(f'lab6/edges_{noise_name}.png', edges_noisy)
    
    print(f"{noise_name}: Clean edges = {np.sum(edges_clean > 0)}, Noisy edges = {np.sum(edges_noisy > 0)}")

print("Images saved to lab6 folder")
