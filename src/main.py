import os
from ocr import recognize_text

train_path = "dataset/train"

images = [f for f in os.listdir(train_path) if f.endswith(".jpg")]

if len(images) == 0:
    print("No images found!")
    exit()

image_path = os.path.join(train_path, images[5])

print("Processing Image:")
print(image_path)

text = recognize_text(image_path)

print("\nDetected Text:")

for t in text:
    print(t)