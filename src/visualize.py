import cv2
import matplotlib.pyplot as plt

def show_image(image, title="Image"):

    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    plt.figure(figsize=(8,6))
    plt.imshow(image)
    plt.title(title)
    plt.axis("off")
    plt.show()

def apply_threshold(gray_image):
    """
    Convert grayscale image to binary image.
    """
    _, thresh = cv2.threshold(gray_image, 0, 255,
                              cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    return thresh


def detect_edges(gray_image):
    """
    Detect edges using Canny.
    """
    return cv2.Canny(gray_image, 100, 200)


def sharpen_image(image):
    """
    Sharpen image.
    """
    kernel = [[0, -1, 0],
              [-1, 5, -1],
              [0, -1, 0]]

    import numpy as np
    kernel = np.array(kernel)

    return cv2.filter2D(image, -1, kernel)


def normalize_image(image):
    """
    Normalize image intensity.
    """
    return cv2.normalize(image, None, 0, 255, cv2.NORM_MINMAX)