import cv2

def resize_image(image, width=640, height=480):
    """
    Resize image to fixed size
    """
    return cv2.resize(image, (width, height))


def convert_to_gray(image):
    """
    Convert image to grayscale
    """
    return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)


def gaussian_blur(image):
    """
    Remove noise using Gaussian Blur
    """
    return cv2.GaussianBlur(image, (5,5), 0)