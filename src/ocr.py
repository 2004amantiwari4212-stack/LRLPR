import easyocr

reader = easyocr.Reader(['en'])

def recognize_text(image_path):

    result = reader.readtext(image_path)

    detected_text = []

    for r in result:
        detected_text.append(r[1])

    return detected_text
