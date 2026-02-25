
# import cv2
# import pytesseract
# from pytesseract import Output
# pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'


# # Path to your image
# image_path = 'T1.jpeg'

# # Load image
# image = cv2.imread(image_path)

# # Convert to RGB (for pytesseract)
# rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

# # Use pytesseract to detect text boxes
# results = pytesseract.image_to_data(rgb, output_type=Output.DICT)

# # Loop over each text detection
# n_boxes = len(results["text"])
# for i in range(n_boxes):
#     if int(results["conf"][i]) > 30:
#         (x, y, w, h) = (results["left"][i], results["top"][i], results["width"][i], results["height"][i])
#         roi = image[y:y + h, x:x + w]
#         blur = cv2.GaussianBlur(roi, (15, 15), 30)
#         # blur = cv2.GaussianBlur(roi, (15, 15), 0)
#         image[y:y + h, x:x + w] = blur

# # Save the output image
# cv2.imwrite('T22blurred_output.jpg', image)

# print("Blurred image saved as 'T55blurred_output.jpg'")



import cv2
import pytesseract
from pytesseract import Output

# Path to tesseract executable
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# Load image
image_path = 'T1.jpeg'
image = cv2.imread(image_path)
orig_image = image.copy()

# Resize for better OCR accuracy
scale_percent = 200  # enlarge image by 200%
width = int(image.shape[1] * scale_percent / 100)
height = int(image.shape[0] * scale_percent / 100)
dim = (width, height)
image = cv2.resize(image, dim, interpolation=cv2.INTER_LINEAR)

# Convert to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Apply adaptive thresholding for better contrast
thresh = cv2.adaptiveThreshold(
    gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY_INV, 25, 15
)

# Detect text
results = pytesseract.image_to_data(thresh, output_type=Output.DICT)

# Initialize text count
text_count = 0

# Loop through each detected text box
for i in range(len(results['text'])):
    text = results['text'][i].strip()
    conf = int(results['conf'][i])

    if conf > 30 and text != "":
        (x, y, w, h) = (results['left'][i], results['top'][i], results['width'][i], results['height'][i])

        print(f"Detected: '{text}' at ({x}, {y}, {w}, {h}) with confidence {conf}")

        # Blur only the text area
        roi = image[y:y + h, x:x + w]
        blur = cv2.GaussianBlur(roi, (31, 31), 999)
        image[y:y + h, x:x + w] = blur

        text_count += 1

# Save blurred result
cv2.imwrite('blurred_text_imageT1.jpeg', image)

print(f"\n✅ {text_count} text areas blurred and detected successfully.")

