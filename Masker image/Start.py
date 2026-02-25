# import cv2
# import numpy as np
# import pytesseract
# from pytesseract import Output
# # Path to tesseract executable
# pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
# from PIL import Image, ImageFilter

# def blur_text_area(image_path, coordinates, blur_radius=10, output_path="blurred_image.jpg"):
#     """
#     Blurs a specific rectangular area in an image.

#     Args:
#         image_path (str): The path to the input image.
#         coordinates (tuple): A tuple (x1, y1, x2, y2) defining the
#                              top-left (x1, y1) and bottom-right (x2, y2)
#                              coordinates of the text area to blur.
#         blur_radius (int): The radius of the Gaussian blur to apply.
#                            Higher values mean more blur.
#         output_path (str): The path to save the blurred image.
#     """
#     try:
#         img = Image.open(image_path)
#         blurred_region = img.crop(coordinates).filter(ImageFilter.GaussianBlur(radius=blur_radius))
#         img.paste(blurred_region, coordinates)
#         img.save(output_path)
#         print(f"Successfully blurred the text area and saved to {output_path}")
#     except FileNotFoundError:
#         print(f"Error: Image not found at {image_path}")
#     except Exception as e:
#         print(f"An error occurred: {e}")

# if __name__ == "__main__":
#     image_file = "T1.jpeg"  # Replace with the path to your image
#     # Define the coordinates of the text area you want to blur
#     # (x1, y1, x2, y2) where (x1, y1) is the top-left and (x2, y2) is the bottom-right corner
#     text_coordinates = (5000, 5000, 5000, 5000)  # Example coordinates, adjust as needed
#     blur_intensity = 385  # Adjust the blur intensity

#     blur_text_area(image_file, text_coordinates, blur_intensity, "blurred_text_image.jpg")

import cv2
import numpy as np
import pytesseract
from pytesseract import Output
# Path to tesseract executable
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
from PIL import Image, ImageFilter, ImageDraw
import pytesseract

def blur_all_text(image_path, blur_radius=10, output_path="blurred_all_text.jpg"):
    """
    Blurs all detected text regions in an image.

    Args:
        image_path (str): The path to the input image.
        blur_radius (int): The radius of the Gaussian blur to apply.
                           Higher values mean more blur.
        output_path (str): The path to save the blurred image.
    """
    try:
        img = Image.open(image_path).convert("RGB")
        draw = ImageDraw.Draw(img)

        # Use pytesseract to get bounding box information for all text
        try:
            text_data = pytesseract.image_to_data(img, output_type=pytesseract.Output.DICT)
        except pytesseract.TesseractNotFoundError:
            print("Error: Tesseract is not installed or not in your PATH.")
            print("Please follow the installation instructions here: https://tesseract-ocr.github.io/tessdoc/Installation.html")
            return

        n_boxes = len(text_data['text'])
        for i in range(n_boxes):
            if int(text_data['conf'][i]) > 30:  # Consider only high confidence detections (lowered threshold)
                (x, y, w, h) = (text_data['left'][i], text_data['top'][i],
                               text_data['width'][i], text_data['height'][i])
                text_region = img.crop((x, y, x + w, y + h))
                blurred_region = text_region.filter(ImageFilter.GaussianBlur(radius=blur_radius))
                img.paste(blurred_region, (x, y))
                # Draw a red rectangle around the blurred text for visualization
                draw.rectangle(((x, y), (x + w, y + h)), outline="red")

        img.save(output_path)
        print(f"Successfully blurred all detected text and saved to {output_path}")

    except FileNotFoundError:
        print(f"Error: Image not found at {image_path}")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    image_file = "T1.jpeg"  # Replace with the path to your image
    blur_intensity = 12  # Adjust the blur intensity

    blur_all_text(image_file, blur_intensity, "blurred_all_text_image.jpg")