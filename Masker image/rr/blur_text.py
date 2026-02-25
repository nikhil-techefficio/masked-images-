
# import cv2
# import easyocr
# import numpy as np
# import os

# # Configuration
# INPUT_IMAGE_PATH = "images_input"
# OUTPUT_IMAGE_PATH = "output_images"
# EXCLUDED_KEYWORDS = ["maruti", "suzuki", "arena"]

# # Ensure output directory exists
# os.makedirs("output_images", exist_ok=True)

# # Load image
# image = cv2.imread(INPUT_IMAGE_PATH)
# if image is None:
#     raise FileNotFoundError(f"Image not found at: {INPUT_IMAGE_PATH}")

# # Initialize OCR
# reader = easyocr.Reader(['en'], gpu=False)
# results = reader.readtext(image)

# # Blur detected text areas, excluding keywords
# for (bbox, text, confidence) in results:
#     text_lower = text.lower()
#     if any(keyword in text_lower for keyword in EXCLUDED_KEYWORDS):
#         print(f"Skipping (excluded): {text}")
#         continue

#     print(f"Blurring: {text} (Confidence: {confidence:.2f})")

#     # Get box corners
#     top_left = tuple(map(int, bbox[0]))
#     bottom_right = tuple(map(int, bbox[2]))

#     # Extract region of interest (ROI)
#     roi = image[top_left[1]:bottom_right[1], top_left[0]:bottom_right[0]]

#     # Apply blur if ROI is valid
#     if roi.size != 0:
#         blurred_roi = cv2.GaussianBlur(roi, (23, 23), 30)
#         image[top_left[1]:bottom_right[1], top_left[0]:bottom_right[0]] = blurred_roi

# # Save result
# cv2.imwrite(OUTPUT_IMAGE_PATH, image)
# print(f"Blurred image saved to {OUTPUT_IMAGE_PATH}")


import cv2
import easyocr
import numpy as np
import os

# Configuration
INPUT_IMAGE_PATH = "images_input"
OUTPUT_IMAGE_PATH = "output_images"
EXCLUDED_KEYWORDS = ["maruti", "suzuki", "arena"]

# Ensure output directory exists
os.makedirs(OUTPUT_IMAGE_PATH, exist_ok=True)

# Initialize OCR
reader = easyocr.Reader(['en'], gpu=False)

# Process each image in the input folder
for filename in os.listdir(INPUT_IMAGE_PATH):
    # Only process image files
    if not filename.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.tiff')):
        continue

    input_file_path = os.path.join(INPUT_IMAGE_PATH, filename)
    image = cv2.imread(input_file_path)

    if image is None:
        print(f"Could not read image: {input_file_path}")
        continue

    results = reader.readtext(image)

    # Blur detected text areas, excluding keywords
    for (bbox, text, confidence) in results:
        text_lower = text.lower()
        if any(keyword in text_lower for keyword in EXCLUDED_KEYWORDS):
            print(f"Skipping (excluded): {text}")
            continue

        print(f"Blurring: {text} (Confidence: {confidence:.2f})")

        top_left = tuple(map(int, bbox[0]))
        bottom_right = tuple(map(int, bbox[2]))

        # Validate coordinates
        if top_left[0] < 0 or top_left[1] < 0 or bottom_right[0] <= top_left[0] or bottom_right[1] <= top_left[1]:
            continue

        roi = image[top_left[1]:bottom_right[1], top_left[0]:bottom_right[0]]

        if roi.size != 0:
            blurred_roi = cv2.GaussianBlur(roi, (23, 23), 30)
            image[top_left[1]:bottom_right[1], top_left[0]:bottom_right[0]] = blurred_roi

    # Save processed image to output folder
    output_file_path = os.path.join(OUTPUT_IMAGE_PATH, filename)
    cv2.imwrite(output_file_path, image)
    print(f"Blurred image saved to {output_file_path}")

print("All images processed.")
