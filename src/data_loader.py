from utils import get_image_files

train_path = "dataset/train"

images = get_image_files(train_path)

print("Total Images:", len(images))
print("First Image:", images[0])