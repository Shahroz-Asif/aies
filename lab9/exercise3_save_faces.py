import cv2
import os

face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

image_path = os.path.join(os.path.dirname(__file__), 'input.jpg')
frame = cv2.imread(image_path)

if frame is None:
    print("Error: Could not load input.jpg")
    exit()

output_dir = 'lab9/detected_faces'
os.makedirs(output_dir, exist_ok=True)

print("Detecting and saving faces...")

gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
gray = cv2.equalizeHist(gray)

faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))

saved_count = 0
for idx, (x, y, w, h) in enumerate(faces):
    cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
    
    face_img = frame[y:y+h, x:x+w]
    filename = f'{output_dir}/face_{idx}.jpg'
    cv2.imwrite(filename, face_img)
    print(f"Saved: {filename}")
    saved_count += 1

cv2.putText(frame, f'Faces: {len(faces)} | Saved: {saved_count}', (10, 30), 
            cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

cv2.imwrite('lab9/save_faces_output.png', frame)
print(f"Total faces saved: {saved_count} in {output_dir}")
print("Output saved to lab9/save_faces_output.png")
