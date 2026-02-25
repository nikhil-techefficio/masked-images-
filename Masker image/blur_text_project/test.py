# from PIL import Image, ImageFilter

# def blur_left_side(image_path, output_path):
#     """
#     Blurs the left side of an image completely.

#     Args:
#         image_path (str): The path to the input image.
#         output_path (str): The path to save the blurred image.
#     """
#     try:
#         img = Image.open(image_path)
#         width, height = img.size

#         # Define the region to blur (left side)
#         blur_region = (0, 0, width // 9, height)

#         # Extract the left region
#         left_region = img.crop(blur_region)

#         # Apply a strong Gaussian blur
#         blurred_left = left_region.filter(ImageFilter.GaussianBlur(radius=100)) # Adjust radius for more/less blur

#         # Paste the blurred region back into the original image
#         img.paste(blurred_left, blur_region)

#         # Save the modified image
#         img.save(output_path)
#         print(f"Successfully blurred the left side and saved to {output_path}")

#     except FileNotFoundError:
#         print(f"Error: Image not found at {image_path}")
#     except Exception as e:
#         print(f"An error occurred: {e}")

# if __name__ == "__main__":
#     input_image = "T1.jpeg"  # Replace with the actual path to your image
#     output_image = "bltwst_image.jpeg" # Replace with the desired output path

#     blur_left_side(input_image, output_image)



# ###Blures the blur region text
# import cv2
# import numpy as np

# # Load the image
# # Replace 'image.jpg' with the actual path to your image
# image = cv2.imread('T1.jpeg')

# # Convert the image to the HSV color space
# hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

# # Define the range of blue color in HSV
# lower_blue = np.array([110, 50, 50])
# upper_blue = np.array([130, 255, 255])

# # Create a mask to isolate the blue region
# mask = cv2.inRange(hsv, lower_blue, upper_blue)

# # Apply a blur to the entire image
# blurred_image = cv2.GaussianBlur(image, (21, 21), 0)  # You can adjust the kernel size (21, 21) for different blur intensities

# # Use the mask to copy the blurred region back onto the original image
# # Wherever the mask is white (255), take the blurred pixel; otherwise, take the original pixel
# result = np.where(mask[:,:,np.newaxis] == 255, blurred_image, image)

# # Display the result
# cv2.imshow('Blurred Blue Region', result)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

# import cv2
# import numpy as np

# def blur_blue_left(image_path, output_path):
#     """
#     Blurs the blue region on the left side of the image and hides white text.

#     Args:
#         image_path (str): The path to the input image.
#         output_path (str): The path to save the modified image.
#     """
#     try:
#         image = cv2.imread(image_path)
#         if image is None:
#             print(f"Error: Could not open or find the image at {image_path}")
#             return

#         height, width, _ = image.shape

#         # Define the left region of interest
#         left_roi = image[:, :width // 2]

#         # Convert the left ROI to HSV color space
#         hsv_left = cv2.cvtColor(left_roi, cv2.COLOR_BGR2HSV)

#         # Define the range of blue color in HSV
#         lower_blue = np.array([100, 50, 50])
#         upper_blue = np.array([140, 255, 255])

#         # Create a mask to isolate the blue region in the left ROI
#         blue_mask_left = cv2.inRange(hsv_left, lower_blue, upper_blue)

#         # Apply a blur to the blue region in the left ROI
#         blurred_blue_left = cv2.GaussianBlur(left_roi, (21, 21), 0)

#         # Combine the blurred blue region with the non-blue parts of the left ROI
#         # Wherever the blue mask is white, use the blurred blue pixel, otherwise use the original pixel
#         modified_left = np.where(blue_mask_left[:, :, np.newaxis] == 255, blurred_blue_left, left_roi)

#         # Replace the left side of the original image with the modified left side
#         image[:, :width // 5] = modified_left

#         # Save the modified image
#         cv2.imwrite(output_path, image)
#         print(f"Successfully blurred the blue area and (partially) hidden white text on the left side, saved to {output_path}")

#     except Exception as e:
#         print(f"An error occurred: {e}")

# if __name__ == "__main__":
#     input_image = "T2.jpeg"  # Replace with the actual path to your image
#     output_image = "T2blurred_blue_left.jpeg" # Replace with the desired output path

#     blur_blue_left(input_image, output_image)

# from PIL import Image, ImageFilter
# import sys

# def blur_navneet_motors(image_path, output_path='blurred_image.jpg', blur_radius=25):
#     """
#     Blur the 'Navneet Motors' text on the blue panel of the image
    
#     Parameters:
#         image_path: Path to the input image
#         output_path: Path to save the output image
#         blur_radius: Strength of blur effect (higher = more blurred)
#     """
#     try:
#         # Load the image
#         image = Image.open(image_path)
        
#         # Define the region to blur - specifically targeting the blue panel with "Navneet Motors"
#         # From the image, we can see the blue panel is on the left side
#         panel_width = int(image.width * 0.18)  # Adjust to cover just the blue panel
#         box = (0, 0, panel_width, image.height)
        
#         # Extract the region
#         region = image.crop(box)
        
#         # Apply strong Gaussian blur to effectively hide the text
#         blurred_region = region.filter(ImageFilter.GaussianBlur(radius=blur_radius))
        
#         # Replace the original region with the blurred version
#         image.paste(blurred_region, box)
        
#         # Save the result
#         image.save(output_path)
#         print(f"Successfully blurred Navneet Motors text and saved to {output_path}")
#         return image
        
#     except Exception as e:
#         print(f"Error processing image: {e}")
#         return None

# # Usage
# if __name__ == "__main__":
#     input_image = sys.argv[1] if len(sys.argv) > 1 else "T2.jpeg"
#     output_image = sys.argv[2] if len(sys.argv) > 2 else "blurred_navneet_motors.jpeg"
#     blur_navneet_motors(input_image, output_image)

# #####A1 Till now 
# import cv2
# import numpy as np

# def blur_text_on_blue_panel(image_path, output_path='blurred_output.jpeg'):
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



import cv2
import numpy as np

def blur_left_blue_text(image_path, output_path):
    # Load image
    img = cv2.imread(image_path)
    if img is None:
        print("Error: Could not load image")
        return

    height, width = img.shape[:2]
    left_width = int(width * 0.30)  # Increased to 30% to ensure coverage

    # Process left region
    left_region = img[:, :left_width].copy()
    
    # Convert to HSV for better color segmentation
    hsv = cv2.cvtColor(left_region, cv2.COLOR_BGR2HSV)
    
    # Wider blue color range (adjust these values if needed)
    lower_blue = np.array([85, 50, 50])
    upper_blue = np.array([135, 255, 255])
    
    # Create blue mask
    blue_mask = cv2.inRange(hsv, lower_blue, upper_blue)
    
    # Enhance mask to cover all blue areas
    kernel = np.ones((7,7), np.uint8)
    blue_mask = cv2.morphologyEx(blue_mask, cv2.MORPH_CLOSE, kernel)
    
    # Find all text-like regions using edge detection
    gray = cv2.cvtColor(left_region, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 50, 150)
    
    # Combine blue mask with edges
    text_mask = cv2.bitwise_and(edges, blue_mask)
    
    # Dilate to connect text components (FIXED THIS LINE)
    text_mask = cv2.dilate(text_mask, np.ones((3,3), np.uint8), iterations=2)
    
    # Find contours of all text regions
    contours, _ = cv2.findContours(text_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    # Blur each detected text region aggressively
    for cnt in contours:
        x,y,w,h = cv2.boundingRect(cnt)
        # Expand the region to ensure full coverage
        padding = 20
        x = max(0, x-padding)
        y = max(0, y-padding)
        w = min(left_region.shape[1]-x, w+2*padding)
        h = min(left_region.shape[0]-y, h+2*padding)
        
        # Apply very strong blur
        left_region[y:y+h, x:x+w] = cv2.GaussianBlur(
            left_region[y:y+h, x:x+w], 
            (99,99), 0
        )
    
    # Merge back into original image
    img[:, :left_width] = left_region
    
    # Save result
    cv2.imwrite(output_path, img)
    print(f"Successfully blurred text on blue background. Saved to {output_path}")

# Usage
blur_left_blue_text('T2.jpeg', 'output_final_fixed.jpeg')