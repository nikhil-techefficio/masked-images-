import cv2
import pytesseract
from pytesseract import Output
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'


# Path to your image
image_path = 'T1.jpeg'

# Load image
image = cv2.imread(image_path)

# Convert to RGB (for pytesseract)
rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

# Use pytesseract to detect text boxes
results = pytesseract.image_to_data(rgb, output_type=Output.DICT)

# Loop over each text detection
n_boxes = len(results["text"])
for i in range(n_boxes):
    if int(results["conf"][i]) > 30:
        (x, y, w, h) = (results["left"][i], results["top"][i], results["width"][i], results["height"][i])
        roi = image[y:y + h, x:x + w]
        blur = cv2.GaussianBlur(roi, (7, 9), 30)
        # blur = cv2.GaussianBlur(roi, (15, 15), 0)
        image[y:y + h, x:x + w] = blur

# Save the output image
cv2.imwrite('T11blurred_output.jpg', image)

print("Blurred image saved as 'blurred_output.jpg'")



