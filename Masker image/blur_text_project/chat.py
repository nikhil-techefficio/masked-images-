# import cv2
# import numpy as np
# from paddleocr import PaddleOCR

# def ultra_precise_text_blur(image_path, output_path):
#     ocr = PaddleOCR(use_angle_cls=True, lang='en')

#     img = cv2.imread(image_path)
#     if img is None:
#         print("Error: Could not load image")
#         return

#     result = ocr.ocr(img, cls=True)
    
#     blur_mask = np.zeros(img.shape[:2], dtype=np.uint8)

#     for line in result:
#         for word in line:
#             text_box = word[0]
#             detected_text = word[1][0].lower().strip()

#             # If both 'maruti' and 'suzuki' are in the text, don't blur
#             if 'maruti' in detected_text and 'suzuki' in detected_text:
#                 continue

#             # Else, mark this region for blurring
#             pts = np.array(text_box, dtype=np.int32)
#             x_min, y_min = pts.min(axis=0)
#             x_max, y_max = pts.max(axis=0)

#             padding = 3
#             cv2.rectangle(blur_mask,
#                          (max(0, x_min-padding), max(0, y_min-padding)),
#                          (min(img.shape[1], x_max+padding), min(img.shape[0], y_max+padding)),
#                          255, -1)

#     blurred_img = cv2.GaussianBlur(img, (51, 51), 0)
#     final_img = np.where(blur_mask[..., None] == 255, blurred_img, img)

#     cv2.imwrite(output_path, final_img)
#     print(f"Blurred image saved to {output_path}")

# # Usage
# ultra_precise_text_blur('T1.jpeg', 'chatT55.jpeg')




# ##Can use it 
# import cv2
# import numpy as np
# from paddleocr import PaddleOCR

# def ultra_precise_text_blur(image_path, output_path):
#     ocr = PaddleOCR(use_angle_cls=True, lang='en')

#     img = cv2.imread(image_path)
#     if img is None:
#         print("Error: Could not load image")
#         return

#     result = ocr.ocr(img, cls=True)
#     blur_mask = np.zeros(img.shape[:2], dtype=np.uint8)

#     for line in result:
#         for word in line:
#             text_box = word[0]
#             detected_text = word[1][0].lower().strip()

#             # Skip any text containing 'maruti' or 'suzuki'
#             if 'maruti' in detected_text or 'suzuki' in detected_text:
#                 continue

#             # Mark other regions for blurring
#             pts = np.array(text_box, dtype=np.int32)
#             x_min, y_min = pts.min(axis=0)
#             x_max, y_max = pts.max(axis=0)

#             padding = 3
#             cv2.rectangle(blur_mask,
#                           (max(0, x_min-padding), max(0, y_min-padding)),
#                           (min(img.shape[1], x_max+padding), min(img.shape[0], y_max+padding)),
#                           255, -1)

#     blurred_img = cv2.GaussianBlur(img, (51, 51), 0)
#     final_img = np.where(blur_mask[..., None] == 255, blurred_img, img)

#     cv2.imwrite(output_path, final_img)
#     print(f"Blurred image saved to {output_path}")

# # Run it on your provided image   Image Preview (7).png
# ultra_precise_text_blur('T5.jpeg', 'chatT55.jpeg')
# ultra_precise_text_blur('Image Preview (7).png', 'chatT55.jpeg')




import cv2
import numpy as np
from paddleocr import PaddleOCR

def ultra_precise_text_blur(image_path, output_path):
    ocr = PaddleOCR(use_angle_cls=True, lang='en') #single language 
    #ocr = PaddleOCR(use_angle_cls=True, lang='multi') #multi language mode 

    img = cv2.imread(image_path)
    if img is None:
        print("Error: Could not load image")
        return

    result = ocr.ocr(img, cls=True)
    blur_mask = np.zeros(img.shape[:2], dtype=np.uint8)

    keywords_to_exclude = ['maruti', 'suzuki']

    for line in result:
        for word in line:
            print(word[1][0])
            text_box = word[0]
            detected_text = word[1][0].lower().strip()

            # Skip any text containing keywords
            if any(keyword in detected_text for keyword in keywords_to_exclude):
                continue

            # Mark other regions for blurring
            pts = np.array(text_box, dtype=np.int32)
            x_min, y_min = pts.min(axis=0)
            x_max, y_max = pts.max(axis=0)

            padding = 3
            cv2.rectangle(blur_mask,
                          (max(0, x_min-padding), max(0, y_min-padding)),
                          (min(img.shape[1], x_max+padding), min(img.shape[0], y_max+padding)),
                          255, -1)

    blurred_img = cv2.GaussianBlur(img, (51, 51), 0)
    final_img = np.where(blur_mask[..., None] == 255, blurred_img, img)

    cv2.imwrite(output_path, final_img)
    print(f"Blurred image saved to {output_path}")

# # Example usage
# source_folder = r'images_input' #ch
# destination_folder = r'output_imagesD' #ch

# ultra_precise_text_blur('Image Preview (7).png', 'chatT55.jpeg')
#ultra_precise_text_blur('T7.jpeg', 'chatT55.jpeg')
ultra_precise_text_blur('T8.jpg', 'chatT55.jpeg')
#ultra_precise_text_blur(source_folder, destination_folder)#ch
