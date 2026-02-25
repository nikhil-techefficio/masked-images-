# import cv2
# import numpy as np
# from paddleocr import PaddleOCR
# import os

# def ultra_precise_text_blur(image_path, output_path, ocr):
#     # Load image
#     img = cv2.imread(image_path)
#     if img is None:
#         print(f"Error: Could not load image {image_path}")
#         return

#     # Detect text regions
#     result = ocr.ocr(img, cls=True)
#     blur_mask = np.zeros(img.shape[:2], dtype=np.uint8)

#     keywords_to_exclude = ['maruti', 'suzuki']

#     for line in result:
#         if line is None:
#             continue
#         for word in line:
#             detected_text = word[1][0].lower().strip()
#             if any(keyword in detected_text for keyword in keywords_to_exclude):
#                 continue  # skip keywords

#             text_box = word[0]
#             pts = np.array(text_box, dtype=np.int32)
#             x_min, y_min = pts.min(axis=0)
#             x_max, y_max = pts.max(axis=0)

#             padding = 3
#             cv2.rectangle(blur_mask,
#                           (max(0, x_min-padding), max(0, y_min-padding)),
#                           (min(img.shape[1], x_max+padding), min(img.shape[0], y_max+padding)),
#                           255, -1)

#     # Apply blur only to marked regions
#     blurred_img = cv2.GaussianBlur(img, (51, 51), 0)
#     final_img = np.where(blur_mask[..., None] == 255, blurred_img, img)

#     # Save result
#     cv2.imwrite(output_path, final_img)
#     print(f"Blurred image saved to {output_path}")

# def process_folder(input_folder, output_folder):
#     # Initialize OCR once
#     ocr = PaddleOCR(use_angle_cls=True, lang='en')

#     # Check if input folder exists
#     if not os.path.exists(input_folder):
#         print(f"Error: Input folder '{input_folder}' not found.")
#         return

#     # Create output folder if not exists
#     os.makedirs(output_folder, exist_ok=True)

#     # Process all images in input folder
#     for filename in os.listdir(input_folder):
#         if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.webp')):
#             input_path = os.path.join(input_folder, filename)
#             output_path = os.path.join(output_folder, f"blurred_{filename}")
#             ultra_precise_text_blur(input_path, output_path, ocr)

# # 📁 Specify input and output folders
# source_folder = r"C:\Users\amit\Desktop\Test Stimulation\blur_text_project\images_input"
# destination_folder = r"C:\Users\amit\Desktop\Test Stimulation\blur_text_project\output_images"

# # Run the batch process
# process_folder(source_folder, destination_folder)





# import cv2
# import numpy as np
# from paddleocr import PaddleOCR
# import os

# # Initialize OCR once
# ocr = PaddleOCR(use_angle_cls=True, lang='en')

# def ultra_precise_text_blur(image_path, output_path):
#     img = cv2.imread(image_path)
#     if img is None:
#         print(f"Error: Could not load image {image_path}")
#         return

#     result = ocr.ocr(img, cls=True)
#     blur_mask = np.zeros(img.shape[:2], dtype=np.uint8)

#     keywords_to_exclude = ['maruti', 'suzuki']

#     for line in result:
#         if line is None:
#             continue
#         for word in line:
#             detected_text = word[1][0].lower().strip()
#             print(detected_text)

#             if any(keyword in detected_text for keyword in keywords_to_exclude):
#                 continue

#             text_box = word[0]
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

# def process_folder(input_folder, output_folder):
#     if not os.path.exists(input_folder):
#         print(f"Error: Input folder '{input_folder}' not found.")
#         return

#     os.makedirs(output_folder, exist_ok=True)

#     for filename in os.listdir(input_folder):
#         if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.webp')):
#             input_path = os.path.join(input_folder, filename)
#             output_path = os.path.join(output_folder, f"blurred_{filename}")
#             ultra_precise_text_blur(input_path, output_path)

# # 📁 Update these folder paths as needed
# source_folder = r"images_input"
# destination_folder = r"output_images1"

# # 🔥 Run batch processing
# process_folder(source_folder, destination_folder)





# import cv2
# import numpy as np
# from paddleocr import PaddleOCR
# import os

# # List of supported languages you want to check
# languages = ['ch', 'ch_doc', 'en', 'korean', 'japan', 'chinese_cht',
#              'ta', 'te', 'ka', 'latin', 'arabic', 'cyrillic', 'devanagari']

# def ultra_precise_text_blur(image_path, output_path):
#     img = cv2.imread(image_path)
#     if img is None:
#         print(f"Error: Could not load image {image_path}")
#         return

#     blur_mask = np.zeros(img.shape[:2], dtype=np.uint8)
#     keywords_to_exclude = ['maruti', 'suzuki']

#     for lang in languages:
#         print(f"Running OCR for language: {lang}")
#         ocr = PaddleOCR(use_angle_cls=True, lang=lang)

#         result = ocr.ocr(img, cls=True)
#         if result is None:
#             continue

#         for line in result:
#             if line is None:
#                 continue
#             for word in line:
#                 if word is None:
#                     continue
#                 detected_text = word[1][0].lower().strip()
#                 print(f"Detected: {detected_text}")

#                 # Skip if it contains excluded keywords
#                 if any(keyword in detected_text for keyword in keywords_to_exclude):
#                     continue

#                 text_box = word[0]
#                 pts = np.array(text_box, dtype=np.int32)
#                 x_min, y_min = pts.min(axis=0)
#                 x_max, y_max = pts.max(axis=0)

#                 padding = 3
#                 cv2.rectangle(blur_mask,
#                               (max(0, x_min-padding), max(0, y_min-padding)),
#                               (min(img.shape[1], x_max+padding), min(img.shape[0], y_max+padding)),
#                               255, -1)

#     blurred_img = cv2.GaussianBlur(img, (51, 51), 0)
#     final_img = np.where(blur_mask[..., None] == 255, blurred_img, img)

#     cv2.imwrite(output_path, final_img)
#     print(f"Blurred image saved to {output_path}")

# def process_folder(input_folder, output_folder):
#     if not os.path.exists(output_folder):
#         os.makedirs(output_folder)

#     for filename in os.listdir(input_folder):
#         if filename.lower().endswith(('.png', '.jpg', '.jpeg')):
#             input_path = os.path.join(input_folder, filename)
#             output_path = os.path.join(output_folder, f"blurred_{filename}")
#             ultra_precise_text_blur(input_path, output_path)

# # Example folders
# source_folder = 'images_input'
# destination_folder = 'output_imagesX'

# process_folder(source_folder, destination_folder)





# import os
# import cv2
# import numpy as np
# from paddleocr import PaddleOCR
# from difflib import SequenceMatcher

# def is_similar(a, b, threshold=0.8):
#     """Check if two strings are similar above a threshold (0.8 = 80%)"""
#     return SequenceMatcher(None, a.lower(), b.lower()).ratio() >= threshold

# def ultra_precise_text_blur(image_path, output_path, languages):
#     ocr_models = [PaddleOCR(use_angle_cls=True, lang=lang) for lang in languages]

#     img = cv2.imread(image_path)
#     if img is None:
#         print(f"Error: Could not load image {image_path}")
#         return

#     blur_mask = np.zeros(img.shape[:2], dtype=np.uint8)

#     # List of keywords / phrases you want to skip blurring
#     keywords_to_exclude = ['maruti', 'suzuki', 'maruti suzuki']

#     for ocr in ocr_models:
#         result = ocr.ocr(img, cls=True)

#         for line in result:
#             if line is None:
#                 continue
#             for word in line:
#                 if word is None:
#                     continue
#                 detected_text = word[1][0]
#                 if detected_text is None:
#                     continue

#                 normalized_text = detected_text.strip()
#                 print(f"Detected: {normalized_text}")

#                 # Skip blurring if detected text is similar to any excluded keyword
#                 if any(is_similar(normalized_text, keyword) for keyword in keywords_to_exclude):
#                     print(f"Skipping: {normalized_text}")
#                     continue

#                 # Otherwise, blur this region
#                 text_box = word[0]
#                 pts = np.array(text_box, dtype=np.int32)
#                 x_min, y_min = pts.min(axis=0)
#                 x_max, y_max = pts.max(axis=0)

#                 padding = 3
#                 cv2.rectangle(blur_mask,
#                               (max(0, x_min - padding), max(0, y_min - padding)),
#                               (min(img.shape[1], x_max + padding), min(img.shape[0], y_max + padding)),
#                               255, -1)

#     # Apply Gaussian blur to those regions only
#     blurred_img = cv2.GaussianBlur(img, (51, 51), 0)
#     final_img = np.where(blur_mask[..., None] == 255, blurred_img, img)

#     cv2.imwrite(output_path, final_img)
#     print(f"Blurred image saved to {output_path}")

# # Process images in a folder
# def process_folder(input_folder, output_folder, languages):
#     if not os.path.exists(input_folder):
#         print(f"Input folder not found: {input_folder}")
#         return
#     if not os.path.exists(output_folder):
#         os.makedirs(output_folder)

#     for filename in os.listdir(input_folder):
#         if filename.lower().endswith(('.png', '.jpg', '.jpeg')):
#             input_path = os.path.join(input_folder, filename)
#             output_path = os.path.join(output_folder, f'blurred_{filename}')
#             ultra_precise_text_blur(input_path, output_path, languages)

# # Example usage
# source_folder = r'images_input'
# destination_folder = r'output_imagesY'

# # Include English and Telugu (add more like 'devanagari' as needed)
# languages = ['en', 'te']

# # Process images
# process_folder(source_folder, destination_folder, languages)





# import os
# import cv2
# import numpy as np
# from paddleocr import PaddleOCR

# def ultra_precise_text_blur(image_path, output_path, languages):
#     ocr_models = [PaddleOCR(use_angle_cls=True, lang=lang) for lang in languages]

#     img = cv2.imread(image_path)
#     if img is None:
#         print(f"Error: Could not load image {image_path}")
#         return

#     blur_mask = np.zeros(img.shape[:2], dtype=np.uint8)

#     keywords_to_exclude = ['maruti', 'suzuki',' su','suz','aren','aren-','suzuk','marut','suzut','suk','Arena','Nex']

#     for ocr in ocr_models:
#         result = ocr.ocr(image_path, cls=True)

#         for line in result:
#             if line is None:
#                 continue
#             for word in line:
#                 if word is None:
#                     continue

#                 detected_text = word[1][0]
#                 if detected_text is None:
#                     continue

#                 normalized_text = detected_text.lower().strip()
#                 print(f"image_path: {image_path}")

#                 print(f"Detected: {normalized_text}")

#                 # Check if it contains any exclusion keyword  image_path
#                 if any(keyword in normalized_text for keyword in keywords_to_exclude):
#                     print(f"Skipping: {normalized_text}")
#                     continue

#                 # Else blur this region
#                 text_box = word[0]
#                 pts = np.array(text_box, dtype=np.int32)
#                 x_min, y_min = pts.min(axis=0)
#                 x_max, y_max = pts.max(axis=0)

#                 padding = 3
#                 cv2.rectangle(blur_mask,
#                               (max(0, x_min - padding), max(0, y_min - padding)),
#                               (min(img.shape[1], x_max + padding), min(img.shape[0], y_max + padding)),
#                               255, -1)

#     # Apply blur
#     blurred_img = cv2.GaussianBlur(img, (51, 51), 0)
#     final_img = np.where(blur_mask[..., None] == 255, blurred_img, img)

#     cv2.imwrite(output_path, final_img)
#     print(f"Blurred image saved to {output_path}")

# def process_folder(input_folder, output_folder, languages):
#     if not os.path.exists(input_folder):
#         print(f"Input folder not found: {input_folder}")
#         return
#     if not os.path.exists(output_folder):
#         os.makedirs(output_folder)

#     for filename in os.listdir(input_folder):
#         if filename.lower().endswith(('.png', '.jpg', '.jpeg')):
#             input_path = os.path.join(input_folder, filename)
#             output_path = os.path.join(output_folder, f'blurred_{filename}')
#             ultra_precise_text_blur(input_path, output_path, languages)

# # Example usage
# # source_folder = r'Dealer-Images'
# destination_folder = r'output_images_final'
# source_folder = r'renamed_images'
# # destination_folder = r'output_imagesY'  renamed_images  images_input
# languages = ['en', 'te']

# process_folder(source_folder, destination_folder, languages)




# import os
# import cv2
# import numpy as np
# from paddleocr import PaddleOCR

# def ultra_precise_text_blur(image_path, output_path, languages):
#     ocr_models = [PaddleOCR(use_angle_cls=True, lang=lang) for lang in languages]
#     img = cv2.imread(image_path)
#     if img is None:
#         print(f"Error: Could not load image {image_path}")
#         return

#     blur_mask = np.zeros(img.shape[:2], dtype=np.uint8)
#     keywords_to_exclude = [
#         'maruti', 'suzuki', 'arena', 'marutisuzuki', 'marutisuzukiarena',
#         ' su', 'suz', 'aren', 'aren-', 'suzuk', 'marut', 'suzut', 'suk', 'nex'
#     ]

#     confidence_threshold = 0.7  # Confidence filter

#     for ocr in ocr_models:
#         result = ocr.ocr(image_path, cls=True)

#         for line in result:
#             if line is None:
#                 continue
#             for word in line:
#                 if word is None:
#                     continue

#                 text_box = word[0]
#                 detected_text = word[1][0]
#                 confidence = word[1][1]

#                 if detected_text is None:
#                     continue

#                 normalized_text = detected_text.lower().strip()

#                 print(f"image_path: {image_path}")
#                 print(f"Detected: {normalized_text} | Confidence: {confidence:.2f}")

#                 # Skip low-confidence and very short random detections
#                 if confidence < confidence_threshold or len(normalized_text) < 3:
#                     print(f"Skipping low confidence/short text: {normalized_text}")
#                     continue

#                 # Check exclusion keywords
#                 if any(ex_kw.lower() in normalized_text for ex_kw in keywords_to_exclude):
#                     print(f"Skipping keyword match: {normalized_text}")
#                     continue

#                 # Blur region
#                 pts = np.array(text_box, dtype=np.int32)
#                 x_min, y_min = pts.min(axis=0)
#                 x_max, y_max = pts.max(axis=0)
#                 padding = 3
#                 cv2.rectangle(
#                     blur_mask,
#                     (max(0, x_min - padding), max(0, y_min - padding)),
#                     (min(img.shape[1], x_max + padding), min(img.shape[0], y_max + padding)),
#                     255, -1
#                 )
#                 print(f"Blurring region: {text_box}")

#     blurred_img = cv2.GaussianBlur(img, (51, 51), 0)
#     final_img = np.where(blur_mask[..., None] == 255, blurred_img, img)
#     cv2.imwrite(output_path, final_img)
#     print(f"Blurred image saved to {output_path}")

# def process_folder(input_folder, output_folder, languages):
#     if not os.path.exists(input_folder):
#         print(f"Input folder not found: {input_folder}")
#         return
#     if not os.path.exists(output_folder):
#         os.makedirs(output_folder)

#     for filename in os.listdir(input_folder):
#         if filename.lower().endswith(('.png', '.jpg', '.jpeg')):
#             input_path = os.path.join(input_folder, filename)
#             output_path = os.path.join(output_folder, f'blurred_{filename}')
#             ultra_precise_text_blur(input_path, output_path, languages)

# # Example usage
# source_folder = r'renamed_images'
# destination_folder = r'output_images_final'
# languages = ['en', 'te']

# process_folder(source_folder, destination_folder, languages)



# import os
# import cv2
# import numpy as np
# import matplotlib.pyplot as plt
# from paddleocr import PaddleOCR

# def ultra_precise_text_blur(image_path, output_path, languages, confidences):
#     ocr_models = [PaddleOCR(use_angle_cls=True, lang=lang) for lang in languages]
#     img = cv2.imread(image_path)
#     if img is None:
#         print(f"Error: Could not load image {image_path}")
#         return

#     blur_mask = np.zeros(img.shape[:2], dtype=np.uint8)
#     keywords_to_exclude = [
#         'maruti', 'suzuki', 'arena', 'marutisuzuki', 'marutisuzukiarena',
#         ' su', 'suz', 'aren', 'aren-', 'suzuk', 'marut', 'suzut', 'suk', 'nex'
#     ]

#     confidence_threshold = 0.7  # Confidence filter

#     for ocr in ocr_models:
#         result = ocr.ocr(image_path, cls=True)

#         for line in result:
#             if line is None:
#                 continue
#             for word in line:
#                 if word is None:
#                     continue

#                 text_box = word[0]
#                 detected_text = word[1][0]
#                 confidence = word[1][1]

#                 if detected_text is None:
#                     continue

#                 confidences.append(confidence)

#                 normalized_text = detected_text.lower().strip()

#                 print(f"image_path: {image_path}")
#                 print(f"Detected: {normalized_text} | Confidence: {confidence:.2f}")

#                 if confidence < confidence_threshold or len(normalized_text) < 3:
#                     print(f"Skipping low confidence/short text: {normalized_text}")
#                     continue

#                 if any(ex_kw.lower() in normalized_text for ex_kw in keywords_to_exclude):
#                     print(f"Skipping keyword match: {normalized_text}")
#                     continue

#                 pts = np.array(text_box, dtype=np.int32)
#                 x_min, y_min = pts.min(axis=0)
#                 x_max, y_max = pts.max(axis=0)
#                 padding = 3
#                 cv2.rectangle(
#                     blur_mask,
#                     (max(0, x_min - padding), max(0, y_min - padding)),
#                     (min(img.shape[1], x_max + padding), min(img.shape[0], y_max + padding)),
#                     255, -1
#                 )
#                 print(f"Blurring region: {text_box}")

#     blurred_img = cv2.GaussianBlur(img, (51, 51), 0)
#     final_img = np.where(blur_mask[..., None] == 255, blurred_img, img)
#     cv2.imwrite(output_path, final_img)
#     print(f"Blurred image saved to {output_path}")

# def process_folder(input_folder, output_folder, languages):
#     if not os.path.exists(input_folder):
#         print(f"Input folder not found: {input_folder}")
#         return
#     if not os.path.exists(output_folder):
#         os.makedirs(output_folder)

#     confidences = []

#     for filename in os.listdir(input_folder):
#         if filename.lower().endswith(('.png', '.jpg', '.jpeg')):
#             input_path = os.path.join(input_folder, filename)
#             output_path = os.path.join(output_folder, f'blurred_{filename}')
#             ultra_precise_text_blur(input_path, output_path, languages, confidences)

#     # Plot histogram after processing all images
#     if confidences:
#         plt.figure(figsize=(10, 6))
#         plt.hist(confidences, bins=20, color='skyblue', edgecolor='black')
#         plt.title('OCR Detection Confidence Scores')
#         plt.xlabel('Confidence Score')
#         plt.ylabel('Number of Detections')
#         plt.grid(axis='y')
#         hist_output_path = os.path.join(output_folder, 'confidences_histogram.png')
#         plt.savefig(hist_output_path)
#         plt.close()
#         print(f"Confidence histogram saved to {hist_output_path}")
#     else:
#         print("No confidences recorded. Possibly no text detected.")

# # Example usage
# source_folder = r'renamed_images'
# destination_folder = r'output_images_final'
# languages = ['en', 'te']

# process_folder(source_folder, destination_folder, languages)






# import os
# import cv2
# import numpy as np
# import matplotlib.pyplot as plt
# from paddleocr import PaddleOCR

# def ultra_precise_text_blur(image_path, output_path, languages, confidences):
#     ocr_models = [PaddleOCR(use_angle_cls=True, lang=lang) for lang in languages]
#     img = cv2.imread(image_path)
#     if img is None:
#         print(f"Error: Could not load image {image_path}")
#         return

#     blur_mask = np.zeros(img.shape[:2], dtype=np.uint8)
#     keywords_to_exclude = [
#         'maruti', 'suzuki', 'arena', 'marutisuzuki', 'marutisuzukiarena',
#         ' su', 'suz', 'aren', 'aren-', 'suzuk', 'marut', 'suzut', 'suk', 'nex'
#     ]

#     confidence_threshold = 0.7  # Confidence filter

#     for ocr in ocr_models:
#         result = ocr.ocr(image_path, cls=True)

#         for line in result:
#             if line is None:
#                 continue
#             for word in line:
#                 if word is None:
#                     continue

#                 text_box = word[0]
#                 detected_text = word[1][0]
#                 confidence = word[1][1]

#                 if detected_text is None:
#                     continue

#                 confidences.append(confidence)

#                 normalized_text = detected_text.lower().strip()

#                 print(f"image_path: {image_path}")
#                 print(f"Detected: {normalized_text} | Confidence: {confidence:.2f}")

#                 if confidence < confidence_threshold or len(normalized_text) < 3:
#                     print(f"Skipping low confidence/short text: {normalized_text}")
#                     continue

#                 if any(ex_kw.lower() in normalized_text for ex_kw in keywords_to_exclude):
#                     print(f"Skipping keyword match: {normalized_text}")
#                     continue

#                 pts = np.array(text_box, dtype=np.int32)
#                 x_min, y_min = pts.min(axis=0)
#                 x_max, y_max = pts.max(axis=0)
#                 padding = 3
#                 cv2.rectangle(
#                     blur_mask,
#                     (max(0, x_min - padding), max(0, y_min - padding)),
#                     (min(img.shape[1], x_max + padding), min(img.shape[0], y_max + padding)),
#                     255, -1
#                 )
#                 print(f"Blurring region: {text_box}")

#     blurred_img = cv2.GaussianBlur(img, (51, 51), 0)
#     final_img = np.where(blur_mask[..., None] == 255, blurred_img, img)
#     cv2.imwrite(output_path, final_img)
#     print(f"Blurred image saved to {output_path}")

# def process_folder(input_folder, output_folder, languages):
#     if not os.path.exists(input_folder):
#         print(f"Input folder not found: {input_folder}")
#         return
#     if not os.path.exists(output_folder):
#         os.makedirs(output_folder)

#     confidences = []

#     for filename in os.listdir(input_folder):
#         if filename.lower().endswith(('.png', '.jpg', '.jpeg')):
#             input_path = os.path.join(input_folder, filename)
#             output_path = os.path.join(output_folder, f'blurred_{filename}')
#             ultra_precise_text_blur(input_path, output_path, languages, confidences)

#     # Plot histogram after processing all images
#     if confidences:
#         plt.figure(figsize=(10, 6))
#         plt.hist(confidences, bins=20, color='skyblue', edgecolor='black')
#         plt.title('OCR Detection Confidence Scores')
#         plt.xlabel('Confidence Score')
#         plt.ylabel('Number of Detections')
#         plt.grid(axis='y')
#         hist_output_path = os.path.join(output_folder, 'confidences_histogram.png')
#         plt.savefig(hist_output_path)
#         print(f"Confidence histogram saved to {hist_output_path}")

#         # Show the histogram live
#         plt.show()

#     else:
#         print("No confidences recorded. Possibly no text detected.")

# # Example usage
# source_folder = r'renamed_images'
# destination_folder = r'output_images_final'
# languages = ['en', 'te']

# #process_folder(source_folder, destination_folder, languages)
# process_folder(source_folder, destination_folder, languages)




# import os
# import cv2
# import numpy as np
# import matplotlib.pyplot as plt
# from paddleocr import PaddleOCR

# def ultra_precise_text_blur(image_path, output_path, languages, confidences):
#     ocr_models = [PaddleOCR(use_angle_cls=True, lang=lang) for lang in languages]
#     img = cv2.imread(image_path)
#     if img is None:
#         print(f"Error: Could not load image {image_path}")
#         return

#     blur_mask = np.zeros(img.shape[:2], dtype=np.uint8)
#     keywords_to_exclude = [
#         'maruti', 'suzuki', 'arena', 'marutisuzuki', 'marutisuzukiarena',
#         ' su', 'suz', 'aren', 'aren-', 'suzuk', 'marut', 'suzut', 'suk', 'nex'
#     ]

#     confidence_threshold = 0.3

#     for ocr in ocr_models:
#         result = ocr.ocr(image_path, cls=True)

#         for line in result:
#             if line is None:
#                 continue
#             for word in line:
#                 if word is None:
#                     continue

#                 text_box = word[0]
#                 detected_text = word[1][0]
#                 confidence = word[1][1]

#                 if detected_text is None:
#                     continue

#                 confidences.append(confidence)
#                 normalized_text = detected_text.lower().strip()

#                 print(f"image_path: {image_path}")
#                 print(f"Detected: {normalized_text} | Confidence: {confidence:.2f}")

#                 if confidence < confidence_threshold or len(normalized_text) < 3:
#                     print(f"Skipping low confidence/short text: {normalized_text}")
#                     continue

#                 if any(ex_kw.lower() in normalized_text for ex_kw in keywords_to_exclude):
#                     print(f"Skipping keyword match: {normalized_text}")
#                     continue

#                 pts = np.array(text_box, dtype=np.int32)
#                 x_min, y_min = pts.min(axis=0)
#                 x_max, y_max = pts.max(axis=0)

#                 # Crop detected region
#                 cropped_region = img[y_min:y_max, x_min:x_max]

#                 if cropped_region.size == 0:
#                     continue

#                 # Calculate average BGR color
#                 avg_color = cv2.mean(cropped_region)[:3]
#                 blue, green, red = avg_color

#                 print(f"Region Avg Color (BGR): {avg_color}")

#                 # If region is dominantly blue, skip blurring
#                 if blue > 120 and blue > (red + 20) and blue > (green + 20):
#                     print(f"Skipping blur for blue-dominant region: {normalized_text}")
#                     continue

#                 padding = 3
#                 cv2.rectangle(
#                     blur_mask,
#                     (max(0, x_min - padding), max(0, y_min - padding)),
#                     (min(img.shape[1], x_max + padding), min(img.shape[0], y_max + padding)),
#                     255, -1
#                 )
#                 print(f"Blurring region: {text_box}")

#     blurred_img = cv2.GaussianBlur(img, (51, 51), 0)
#     final_img = np.where(blur_mask[..., None] == 255, blurred_img, img)
#     cv2.imwrite(output_path, final_img)
#     print(f"Blurred image saved to {output_path}")

# def process_folder(input_folder, output_folder, languages):
#     if not os.path.exists(input_folder):
#         print(f"Input folder not found: {input_folder}")
#         return
#     if not os.path.exists(output_folder):
#         os.makedirs(output_folder)

#     confidences = []

#     for filename in os.listdir(input_folder):
#         if filename.lower().endswith(('.png', '.jpg', '.jpeg')):
#             input_path = os.path.join(input_folder, filename)
#             output_path = os.path.join(output_folder, f'blurred_{filename}')
#             ultra_precise_text_blur(input_path, output_path, languages, confidences)

#     if confidences:
#         plt.figure(figsize=(10, 6))
#         plt.hist(confidences, bins=20, color='skyblue', edgecolor='black')
#         plt.title('OCR Detection Confidence Scores')
#         plt.xlabel('Confidence Score')
#         plt.ylabel('Number of Detections')
#         plt.grid(axis='y')
#         hist_output_path = os.path.join(output_folder, 'confidences_histogram.png')
#         plt.savefig(hist_output_path)
#         print(f"Confidence histogram saved to {hist_output_path}")

#         # Show the histogram live
#         plt.show()

#     else:
#         print("No confidences recorded. Possibly no text detected.")

# # Example usage
# source_folder = r'renamed_images'
# destination_folder = r'output_images_final'
# languages = ['en', 'te']

# process_folder(source_folder, destination_folder, languages)


import os
import cv2
import numpy as np
import matplotlib.pyplot as plt
from paddleocr import PaddleOCR
import pytesseract
import easyocr
import pytesseract
from pytesseract import Output
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def initialize_ocr_engines(languages):
    paddle_ocr_models = [PaddleOCR(use_angle_cls=True, lang=lang) for lang in languages]
    easyocr_reader = easyocr.Reader(['en'])
    return paddle_ocr_models, easyocr_reader

def detect_text_multi_ocr(image_path, paddle_ocr_models, easyocr_reader):
    detections = []

    img = cv2.imread(image_path)
    h, w = img.shape[:2]

    # PaddleOCR
    for ocr in paddle_ocr_models:
        result = ocr.ocr(image_path, cls=True)
        for line in result:
            if line is None:
                continue
            for word in line:
                if word is None:
                    continue
                box = word[0]
                text = word[1][0]
                confidence = word[1][1]
                detections.append((box, text.lower().strip(), confidence))

    # EasyOCR
    easy_results = easyocr_reader.readtext(image_path)
    for (bbox, text, confidence) in easy_results:
        detections.append((bbox, text.lower().strip(), confidence))

    # Tesseract
    tesseract_data = pytesseract.image_to_data(img, output_type=pytesseract.Output.DICT)
    for i in range(len(tesseract_data['text'])):
        text = tesseract_data['text'][i].strip().lower()
        conf = int(tesseract_data['conf'][i])
        if text and conf > 50:
            x, y, w_box, h_box = (tesseract_data['left'][i], tesseract_data['top'][i],
                                  tesseract_data['width'][i], tesseract_data['height'][i])
            box = [(x, y), (x + w_box, y), (x + w_box, y + h_box), (x, y + h_box)]
            detections.append((box, text, conf / 100))

    return detections

def blur_sensitive_text(image_path, output_path, paddle_ocr_models, easyocr_reader):
    img = cv2.imread(image_path)
    if img is None:
        print(f"Could not load {image_path}")
        return

    blur_mask = np.zeros(img.shape[:2], dtype=np.uint8)
    detections = detect_text_multi_ocr(image_path, paddle_ocr_models, easyocr_reader)
    keywords_to_exclude = [
        'maruti', 'suzuki', 'arena', 'marutisuzuki', 'nexa'
    ]
    confidence_threshold = 0.7

    for (box, text, conf) in detections:
        if len(text) < 3:
            continue

        # If any exclude keyword is present — skip
        if any(kw in text for kw in keywords_to_exclude):
            print(f"Skipping {text} due to keyword match.")
            continue

        if conf < confidence_threshold:
            continue

        pts = np.array(box, dtype=np.int32)
        x_min, y_min = pts.min(axis=0)
        x_max, y_max = pts.max(axis=0)

        if x_max <= x_min or y_max <= y_min:
            continue

        region = img[y_min:y_max, x_min:x_max]
        if region.size == 0:
            continue

        # Average color in BGR
        avg_color = cv2.mean(region)[:3]
        blue, green, red = avg_color

        if blue > 120 and blue > red + 20 and blue > green + 20:
            print(f"Skipping {text} — blue dominant region")
            continue

        padding = 3
        cv2.rectangle(
            blur_mask,
            (max(0, x_min - padding), max(0, y_min - padding)),
            (min(img.shape[1], x_max + padding), min(img.shape[0], y_max + padding)),
            255, -1
        )

    blurred_img = cv2.GaussianBlur(img, (51, 51), 0)
    final_img = np.where(blur_mask[..., None] == 255, blurred_img, img)
    cv2.imwrite(output_path, final_img)
    print(f"Blurred image saved to {output_path}")

def process_folder(input_folder, output_folder, languages):
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    paddle_ocr_models, easyocr_reader = initialize_ocr_engines(languages)

    for filename in os.listdir(input_folder):
        if filename.lower().endswith(('.png', '.jpg', '.jpeg')):
            input_path = os.path.join(input_folder, filename)
            output_path = os.path.join(output_folder, f'blurred_{filename}')
            blur_sensitive_text(input_path, output_path, paddle_ocr_models, easyocr_reader)

# Usage
source_folder = 'renamed_images'
destination_folder = 'output_images_multiocr'
languages = ['en', 'te']

process_folder(source_folder, destination_folder, languages)
