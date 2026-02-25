
import cv2
import numpy as np
import pytesseract
import pytesseract
import easyocr
import pytesseract
from pytesseract import Output
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'


# Uncomment and update this path if Tesseract is not in PATH
# pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def is_blue_text(image, box):
    x, y, w, h = box
    roi = image[y:y+h, x:x+w]
    if roi.size == 0:
        return False
    hsv = cv2.cvtColor(roi, cv2.COLOR_BGR2HSV)
    lower_blue = np.array([90, 50, 50])
    upper_blue = np.array([130, 255, 255])
    mask = cv2.inRange(hsv, lower_blue, upper_blue)
    blue_ratio = cv2.countNonZero(mask) / (roi.shape[0] * roi.shape[1])
    return blue_ratio > 0.2

def process_image(image_path, output_path):
    image = cv2.imread(image_path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    data = pytesseract.image_to_data(gray, output_type=pytesseract.Output.DICT)

    for i in range(len(data['text'])):
        text = data['text'][i].strip().lower().replace(" ", "")
        if text == '':
            continue

        x, y, w, h = data['left'][i], data['top'][i], data['width'][i], data['height'][i]

        if 'marutisuzuki' in text:
            if is_blue_text(image, (x, y, w, h)):
                print(f"Skipping blue text: {text}")
                continue

        print(f"Blurring text: {text}")
        roi = image[y:y+h, x:x+w]
        blur = cv2.GaussianBlur(roi, (31, 31), 0)
        image[y:y+h, x:x+w] = blur

    cv2.imwrite(output_path, image)
    print(f"Blurred image saved to {output_path}")

# Example usage
process_image('images_input', 'output_images')
