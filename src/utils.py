import os

def get_image_files(folder_path):
    """
    Returns all image file paths from a folder.
    """

    image_extensions = (".jpg", ".jpeg", ".png")

    image_files = []

    for file in os.listdir(folder_path):

        if file.lower().endswith(image_extensions):

            image_files.append(os.path.join(folder_path, file))

    return sorted(image_files)