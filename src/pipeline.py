from data_loader import load_image
from preprocess import preprocess_image
from ocr import recognize_text


def run_pipeline(image_path):
    print("Step 1: Loading Image...")
    image = load_image(image_path)

    print("Step 2: Preprocessing...")
    processed = preprocess_image(image)

    print("Step 3: OCR...")
    text = recognize_text(processed)

    print("\n========== RESULT ==========")
    print("Recognized Plate:", text)

from data_loader import load_image
from preprocess import preprocess_image
from ocr import recognize_text


def run_pipeline(image_path):
    print("=" * 50)
    print("LRLPR Pipeline Started")
    print("=" * 50)

    # Load Image
    image = load_image(image_path)

    # Preprocess
    processed = preprocess_image(image)

    # OCR
    text = recognize_text(processed)

    print("\n========== FINAL RESULT ==========")
    print("Detected Plate :", text)

    return text