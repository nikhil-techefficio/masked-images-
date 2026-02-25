# #####A1 Till now 
# import cv2
# import numpy as np

# def blur_text_on_blue_panel(image_path, output_path='T1blurred_output.jpeg'):
#     # Load image
#     image = cv2.imread(image_path)
#     if image is None:
#         print(f"Error: Could not read image {image_path}")
#         return
    
#     # Convert to HSV for color segmentation
#     hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    
#     # Define blue color range (tuned for the specific blue in your image)
#     lower_blue = np.array([100, 50, 50])
#     upper_blue = np.array([140, 255, 255])
    
#     # Create mask for blue regions
#     blue_mask = cv2.inRange(hsv, lower_blue, upper_blue)
    
#     # Clean up mask with morphological operations
#     kernel = np.ones((5,5), np.uint8)
#     blue_mask = cv2.morphologyEx(blue_mask, cv2.MORPH_CLOSE, kernel)
    
#     # Find contours in the blue mask
#     contours, _ = cv2.findContours(blue_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
#     # Create a copy of the original image for output
#     result = image.copy()
    
#     # Process each blue region
#     for contour in contours:
#         # Filter small contours
#         if cv2.contourArea(contour) < 1000:  # Adjust threshold as needed
#             continue
            
#         # Get bounding rectangle for the contour
#         x, y, w, h = cv2.boundingRect(contour)
        
#         # Extract the region
#         roi = image[y:y+h, x:x+w]
        
#         # Apply strong Gaussian blur
#         blurred_roi = cv2.GaussianBlur(roi, (51, 51), 0)
        
#         # Replace the region in the result image
#         result[y:y+h, x:x+w] = blurred_roi
    
#     # Save the result
#     cv2.imwrite(output_path, result)
#     print(f"Blurred blue panels saved as {output_path}")

# # Example usage
# blur_text_on_blue_panel('T2.jpeg')



# import cv2
# import numpy as np

# def blur_left_blue_text(image_path, output_path):
#     # Load image
#     img = cv2.imread(image_path)
#     if img is None:
#         print("Error: Could not load image")
#         return

#     height, width = img.shape[:2]
#     left_width = int(width * 0.30)  # Increased to 30% to ensure coverage

#     # Process left region
#     left_region = img[:, :left_width].copy()
    
#     # Convert to HSV for better color segmentation
#     hsv = cv2.cvtColor(left_region, cv2.COLOR_BGR2HSV)
    
#     # Wider blue color range (adjust these values if needed)
#     lower_blue = np.array([85, 50, 50])
#     upper_blue = np.array([135, 255, 255])
    
#     # Create blue mask
#     blue_mask = cv2.inRange(hsv, lower_blue, upper_blue)
    
#     # Enhance mask to cover all blue areas
#     kernel = np.ones((7,7), np.uint8)
#     blue_mask = cv2.morphologyEx(blue_mask, cv2.MORPH_CLOSE, kernel)
    
#     # Find all text-like regions using edge detection
#     gray = cv2.cvtColor(left_region, cv2.COLOR_BGR2GRAY)
#     edges = cv2.Canny(gray, 50, 150)
    
#     # Combine blue mask with edges
#     text_mask = cv2.bitwise_and(edges, blue_mask)
    
#     # Dilate to connect text components (FIXED THIS LINE)
#     text_mask = cv2.dilate(text_mask, np.ones((3,3), np.uint8), iterations=2)
    
#     # Find contours of all text regions
#     contours, _ = cv2.findContours(text_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
#     # Blur each detected text region aggressively
#     for cnt in contours:
#         x,y,w,h = cv2.boundingRect(cnt)
#         # Expand the region to ensure full coverage
#         padding = 20
#         x = max(0, x-padding)
#         y = max(0, y-padding)
#         w = min(left_region.shape[1]-x, w+2*padding)
#         h = min(left_region.shape[0]-y, h+2*padding)
        
#         # Apply very strong blur
#         left_region[y:y+h, x:x+w] = cv2.GaussianBlur(
#             left_region[y:y+h, x:x+w], 
#             (99,99), 0
#         )
    
#     # Merge back into original image
#     img[:, :left_width] = left_region
    
#     # Save result
#     cv2.imwrite(output_path, img)
#     print(f"Successfully blurred text on blue background. Saved to {output_path}")

# # Usage
# blur_left_blue_text('T2.jpeg', 'output_final_fixed.jpeg')





# import cv2
# import numpy as np

# def blur_text_on_blue(image_path, output_path):
#     # Load the image
#     img = cv2.imread(image_path)
#     if img is None:
#         print("Error: Could not load image")
#         return

#     height, width = img.shape[:2]
    
#     # Process left 25% of the image
#     left_region = img[:, :int(width*0.23)].copy()
    
#     # Convert to HSV for better color detection
#     hsv = cv2.cvtColor(left_region, cv2.COLOR_BGR2HSV)
    
#     # Blue color range (adjust if needed)
#     lower_blue = np.array([90, 60, 40])
#     upper_blue = np.array([130, 255, 255])
#     blue_mask = cv2.inRange(hsv, lower_blue, upper_blue)
    
#     # Clean up the mask
#     kernel = np.ones((5,5), np.uint8)
#     blue_mask = cv2.morphologyEx(blue_mask, cv2.MORPH_CLOSE, kernel)
    
#     # Detect text using adaptive thresholding
#     gray = cv2.cvtColor(left_region, cv2.COLOR_BGR2GRAY)
#     thresh = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
#                                  cv2.THRESH_BINARY_INV, 11, 2)
    
#     # Combine with blue mask to get only text on blue
#     text_mask = cv2.bitwise_and(thresh, blue_mask)
    
#     # Find contours of text regions
#     contours, _ = cv2.findContours(text_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
#     # Create a mask for blurring
#     blur_mask = np.zeros_like(blue_mask)
    
#     # Draw contours on blur mask with padding
#     for cnt in contours:
#         x,y,w,h = cv2.boundingRect(cnt)
#         padding = 15  # Extra pixels around text
#         cv2.rectangle(blur_mask, 
#                      (max(0,x-padding), max(0,y-padding)),
#                      (min(width,x+w+padding), min(height,y+h+padding)),
#                      255, -1)
    
#     # Apply blur only to masked areas
#     blurred = cv2.GaussianBlur(left_region, (75,75), 0)
#     left_region = np.where(blur_mask[...,None]==255, blurred, left_region)
    
#     # Merge back into original image
#     img[:, :int(width*0.23)] = left_region
    
#     # Save result
#     cv2.imwrite(output_path, img)
#     print(f"Success! Blurred text saved to {output_path}")

# # Run the function
# blur_text_on_blue('T2.jpeg', 'output_precise_blur.jpeg')





# ## Test stimulation with (94%) accuracy

# import cv2
# import numpy as np
# from paddleocr import PaddleOCR

# def ultra_precise_text_blur(image_path, output_path):
#     # Initialize PaddleOCR (will auto-download models on first run)
#     ocr = PaddleOCR(use_angle_cls=True, lang='en')
    
#     # Load image
#     img = cv2.imread(image_path)
#     if img is None:
#         print("Error: Could not load image")
#         return

#     # Detect text regions using PaddleOCR
#     result = ocr.ocr(img, cls=True)
    
#     # Create blank mask for blur areas
#     blur_mask = np.zeros(img.shape[:2], dtype=np.uint8)
    
#     # Process each detected text region
#     for line in result:
#         for word in line:
#             text_box = word[0]  # Get coordinates
#             # Convert to rectangle format
#             pts = np.array(text_box, dtype=np.int32)
#             x_min, y_min = pts.min(axis=0)
#             x_max, y_max = pts.max(axis=0)
            
#             # Add 2px padding and mark on mask
#             cv2.rectangle(blur_mask,
#                          (max(0, x_min-2), max(0, y_min-2)),
#                          (min(img.shape[1], x_max+2), min(img.shape[0], y_max+2)),
#                          255, -1)

#     # Apply blur only to marked regions
#     blurred_img = cv2.GaussianBlur(img, (51,51), 0)
#     final_img = np.where(blur_mask[...,None]==255, blurred_img, img)
    
#     # Save result
#     cv2.imwrite(output_path, final_img)
#     print(f"Precisely blurred text saved to {output_path}")

# # First install required packages:
# # pip install paddleocr opencv-python numpy
# ultra_precise_text_blur('T5.PNG', 'output_ultra_preciseT55.jpeg')


##### Best  of it 
import cv2
import numpy as np
from paddleocr import PaddleOCR

def text_only_blur(image_path, output_path):
    # Load image
    img = cv2.imread(image_path)
    if img is None:
        raise ValueError("Failed to load image")

    # Initialize OCR (disable unnecessary features)
    ocr = PaddleOCR(
        use_angle_cls=False,
        lang='en',
        det_limit_side_len=img.shape[0],  # Full image size
        det_db_unclip_ratio=1.5,  # More generous text detection
        rec_algorithm='CRNN'  # Reliable recognition
    )

    # Create logo protection mask (adjust coordinates)
    protected_mask = np.zeros(img.shape[:2], dtype=np.uint8)
    logo_x1, logo_y1 = int(img.shape[1]*0.6), 0  # Right side
    logo_x2, logo_y2 = img.shape[1], int(img.shape[0]*0.3)
    cv2.rectangle(protected_mask, (logo_x1, logo_y1), (logo_x2, logo_y2), 255, -1)

    # Detect text
    result = ocr.ocr(img, cls=False)  # Disable classification for speed

    # Create precise blur mask
    blur_mask = np.zeros(img.shape[:2], dtype=np.uint8)
    
    for line in result:
        for word in line:
            text_box, (text, confidence) = word
            # Skip logo text
            if any(x in text.lower() for x in ['maruti', 'suzuki', 'arena']):
                continue
                
            # Get text coordinates
            pts = np.array(text_box, dtype=np.int32)
            x1, y1 = pts.min(axis=0)
            x2, y2 = pts.max(axis=0)
            
            # Verify not in protected area
            if not protected_mask[y1:y2, x1:x2].any():
                # Add 2px padding
                x1 = max(0, x1-2)
                y1 = max(0, y1-2)
                x2 = min(img.shape[1], x2+2)
                y2 = min(img.shape[0], y2+2)
                
                # Mark for blurring
                cv2.rectangle(blur_mask, (x1,y1), (x2,y2), 255, -1)

    # Apply selective blur
    blurred = cv2.GaussianBlur(img, (51,51), 0)
    final_img = np.where(blur_mask[...,None]==255, blurred, img)
    
    # Save result
    cv2.imwrite(output_path, final_img)
    print(f"Success! Only text blurred. Saved to {output_path}")

# Run it
text_only_blur('Image Preview (5).png', 'Newoutput_ultra_preciseT55.jpeg')
#text_only_blur('T5.jpeg', 'Newoutput_ultra_preciseT55.jpeg')