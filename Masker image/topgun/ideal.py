# import os
# import shutil
# import easyocr
# import cv2
# import numpy as np
# import re
# from datetime import datetime

# class NumberPlateDetector:
#     def __init__(self, languages=['en']):
#         """Initialize EasyOCR reader for number plate detection"""
#         print("Initializing EasyOCR for number plate detection...")
#         self.reader = easyocr.Reader(languages, gpu=False)  # Set gpu=True if you have NVIDIA GPU
#         print("EasyOCR initialized successfully!")
    
#     def is_valid_number_plate(self, text):
#         """Check if detected text looks like a valid number plate"""
#         # Remove spaces and special characters
#         clean_text = re.sub(r'[^A-Za-z0-9]', '', text.upper())
        
#         # Indian number plate patterns (adjust for your region)
#         # Format: 2 letters + 2 digits + 1/2 letters + 4 digits
#         # Examples: KA01AB1234, TN09C5678, etc.
#         indian_pattern = re.match(r'^[A-Z]{2}\d{2}[A-Z]{1,2}\d{4}$', clean_text)
        
#         # Generic pattern: mix of letters and numbers, 6-10 characters
#         generic_pattern = len(clean_text) >= 6 and len(clean_text) <= 10 and any(c.isdigit() for c in clean_text) and any(c.isalpha() for c in clean_text)
        
#         return indian_pattern or generic_pattern
    
#     def detect_number_plate(self, img_path):
#         """Detect number plate text from car image"""
#         try:
#             results = self.reader.readtext(img_path)
            
#             # Filter results for number plate-like text
#             candidates = []
#             for (bbox, text, confidence) in results:
#                 if confidence > 0.6:  # Higher confidence for number plates
#                     clean_text = re.sub(r'[^A-Za-z0-9]', '', text.upper())
#                     if self.is_valid_number_plate(text):
#                         candidates.append((clean_text, confidence))
            
#             # Return the candidate with highest confidence
#             if candidates:
#                 candidates.sort(key=lambda x: x[1], reverse=True)
#                 return candidates[0][0]
            
#             return None
            
#         except Exception as e:
#             print(f"Error processing {img_path}: {str(e)}")
#             return None
    
#     def preprocess_image_for_plates(self, img_path):
#         """Preprocess image to enhance number plate detection"""
#         try:
#             # Read image
#             img = cv2.imread(img_path)
            
#             # Convert to grayscale
#             gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            
#             # Apply noise reduction
#             denoised = cv2.fastNlMeansDenoising(gray)
            
#             # Enhance contrast
#             enhanced = cv2.convertScaleAbs(denoised, alpha=1.5, beta=0)
            
#             # Save preprocessed image temporarily
#             temp_path = "temp_processed.jpg"
#             cv2.imwrite(temp_path, enhanced)
            
#             return temp_path
            
#         except Exception as e:
#             print(f"Preprocessing failed for {img_path}: {str(e)}")
#             return img_path

# def sanitize_filename(text):
#     """Convert number plate text to valid filename/folder name"""
#     # Remove any characters that aren't alphanumeric
#     clean = re.sub(r'[^A-Za-z0-9]', '', text.upper())
#     return clean if clean else f"UNKNOWN_{datetime.now().strftime('%Y%m%d_%H%M%S')}"

# def process_car_images(input_folder="carimages"):
#     """
#     Main function to process car images and organize by number plates
    
#     Args:
#         input_folder: Folder containing car images (default: "carimages")
#     """
    
#     print(f"Starting number plate detection in folder: {input_folder}")
#     print("=" * 60)
    
#     # Check if input folder exists
#     if not os.path.exists(input_folder):
#         print(f"Error: Folder '{input_folder}' not found!")
#         print(f"Please create the folder and add car images to it.")
#         return
    
#     # Initialize detector
#     detector = NumberPlateDetector(['en'])
    
#     # Supported image extensions
#     supported_extensions = ('.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.webp')
    
#     # Get all image files
#     image_files = [f for f in os.listdir(input_folder) 
#                    if f.lower().endswith(supported_extensions)]
    
#     if not image_files:
#         print(f"No image files found in '{input_folder}' folder!")
#         print(f"Supported formats: {', '.join(supported_extensions)}")
#         return
    
#     print(f"Found {len(image_files)} image files to process")
#     print("-" * 40)
    
#     # Process statistics
#     processed_count = 0
#     failed_count = 0
    
#     # Process each image
#     for i, image_name in enumerate(image_files, 1):
#         image_path = os.path.join(input_folder, image_name)
        
#         print(f"[{i}/{len(image_files)}] Processing: {image_name}")
        
#         # Detect number plate
#         number_plate = detector.detect_number_plate(image_path)
        
#         if number_plate:
#             # Create sanitized folder name
#             folder_name = sanitize_filename(number_plate)
            
#             # Create number plate folder inside input folder
#             plate_folder = os.path.join(input_folder, folder_name)
#             os.makedirs(plate_folder, exist_ok=True)
            
#             # Get file extension
#             file_extension = os.path.splitext(image_name)[1]
            
#             # New image name is the number plate text
#             new_image_name = f"{folder_name}{file_extension}"
            
#             # Destination path
#             dest_path = os.path.join(plate_folder, new_image_name)
            
#             # Handle duplicate names
#             counter = 1
#             original_dest = dest_path
#             while os.path.exists(dest_path):
#                 name_without_ext = os.path.splitext(original_dest)[0]
#                 dest_path = f"{name_without_ext}_{counter}{file_extension}"
#                 counter += 1
            
#             # Copy image to new location
#             try:
#                 shutil.copy2(image_path, dest_path)
#                 print(f"  ✓ Detected: {number_plate}")
#                 print(f"  ✓ Saved as: {os.path.relpath(dest_path)}")
#                 processed_count += 1
#             except Exception as e:
#                 print(f"  ✗ Error copying file: {str(e)}")
#                 failed_count += 1
#         else:
#             print(f"  ✗ No number plate detected")
#             failed_count += 1
        
#         print()
    
#     # Clean up temporary files
#     if os.path.exists("temp_processed.jpg"):
#         os.remove("temp_processed.jpg")
    
#     # Final summary
#     print("=" * 60)
#     print("PROCESSING COMPLETE")
#     print("=" * 60)
#     print(f"Total images processed: {len(image_files)}")
#     print(f"Successfully organized: {processed_count}")
#     print(f"Failed to process: {failed_count}")
#     print(f"Success rate: {(processed_count/len(image_files)*100):.1f}%")
    
#     if processed_count > 0:
#         print(f"\nOrganized images can be found in subfolders within '{input_folder}'")

# def process_with_options():
#     """Interactive version with options"""
#     print("Number Plate Detection and Organization Tool")
#     print("=" * 50)
    
#     # Get input folder
#     folder_path = input("Enter folder path containing car images (or press Enter for 'carimages'): ").strip()
#     if not folder_path:
#         folder_path = "carimages"
    
#     # Remove quotes if present
#     folder_path = folder_path.strip('"\'')
    
#     # Process images
#     process_car_images(folder_path)

# def create_sample_structure():
#     """Create sample folder structure for testing"""
#     base_folder = "carimages"
#     if not os.path.exists(base_folder):
#         os.makedirs(base_folder)
#         print(f"Created folder: {base_folder}")
#         print("Please add your car images to this folder and run the script again.")
#         return True
#     return False

# def main():
#     """Main execution function"""
#     print("🚗 Car Number Plate Detection & Organization Tool")
#     print("=" * 55)
    
#     while True:
#         print("\nChoose an option:")
#         print("1. Process images in 'carimages' folder")
#         print("2. Specify custom folder path")
#         print("3. Create sample 'carimages' folder")
#         print("4. Exit")
        
#         choice = input("\nEnter your choice (1-4): ").strip()
        
#         if choice == '1':
#             process_car_images("carimages")
            
#         elif choice == '2':
#             process_with_options()
            
#         elif choice == '3':
#             if create_sample_structure():
#                 continue
#             else:
#                 print("Folder 'carimages' already exists!")
                
#         elif choice == '4':
#             print("Goodbye! 👋")
#             break
            
#         else:
#             print("Invalid choice. Please enter 1-4.")
        
#         input("\nPress Enter to continue...")

# if __name__ == "__main__":
#     # Check if required packages are installed
#     try:
#         import easyocr
#         import cv2
#         print("✓ All required packages are available")
#     except ImportError as e:
#         print(f"✗ Missing package: {e}")
#         print("\nPlease install required packages:")
#         print("pip install easyocr opencv-python")
#         exit(1)
    
#     # Run main program
#     main()





import os
import shutil
import easyocr
import cv2
import numpy as np
import re
from datetime import datetime
import pytesseract
from PIL import Image, ImageEnhance

class EnhancedNumberPlateDetector:
    def __init__(self, languages=['en']):
        """Initialize enhanced OCR readers"""
        print("Initializing Enhanced Number Plate Detection System...")
        
        # Initialize EasyOCR
        self.easyocr_reader = easyocr.Reader(languages, gpu=False)
        
        # Initialize preprocessing options
        self.preprocessing_methods = [
            'original',
            'grayscale_enhanced',
            'adaptive_threshold',
            'morphological',
            'edge_enhanced',
            'brightness_contrast'
        ]
        
        print("✓ Enhanced detection system ready!")
    
    def preprocess_image(self, image_path, method='original'):
        """Apply different preprocessing methods"""
        img = cv2.imread(image_path)
        
        if method == 'original':
            return img
        
        elif method == 'grayscale_enhanced':
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            # Apply CLAHE (Contrast Limited Adaptive Histogram Equalization)
            clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8,8))
            enhanced = clahe.apply(gray)
            return cv2.cvtColor(enhanced, cv2.COLOR_GRAY2BGR)
        
        elif method == 'adaptive_threshold':
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            # Gaussian blur
            blurred = cv2.GaussianBlur(gray, (5, 5), 0)
            # Adaptive threshold
            thresh = cv2.adaptiveThreshold(blurred, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
                                         cv2.THRESH_BINARY, 11, 2)
            return cv2.cvtColor(thresh, cv2.COLOR_GRAY2BGR)
        
        elif method == 'morphological':
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            # Apply morphological operations
            kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3))
            processed = cv2.morphologyEx(gray, cv2.MORPH_CLOSE, kernel)
            processed = cv2.morphologyEx(processed, cv2.MORPH_OPEN, kernel)
            return cv2.cvtColor(processed, cv2.COLOR_GRAY2BGR)
        
        elif method == 'edge_enhanced':
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            # Edge detection
            edges = cv2.Canny(gray, 100, 200)
            # Dilate edges
            kernel = np.ones((2,2), np.uint8)
            dilated = cv2.dilate(edges, kernel, iterations=1)
            # Combine with original
            enhanced = cv2.addWeighted(gray, 0.8, dilated, 0.2, 0)
            return cv2.cvtColor(enhanced, cv2.COLOR_GRAY2BGR)
        
        elif method == 'brightness_contrast':
            # Auto brightness and contrast adjustment
            lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
            l, a, b = cv2.split(lab)
            l = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8,8)).apply(l)
            enhanced = cv2.merge([l, a, b])
            return cv2.cvtColor(enhanced, cv2.COLOR_LAB2BGR)
        
        return img
    
    def detect_plate_regions_yolo(self, image_path):
        """Detect number plate regions using basic computer vision (YOLO alternative)"""
        try:
            img = cv2.imread(image_path)
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            
            # Find rectangular regions that might be plates
            # Apply edge detection
            edges = cv2.Canny(gray, 50, 150, apertureSize=3)
            
            # Find contours
            contours, _ = cv2.findContours(edges, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
            
            plate_candidates = []
            
            for contour in contours:
                # Get bounding rectangle
                x, y, w, h = cv2.boundingRect(contour)
                
                # Filter based on aspect ratio and size
                aspect_ratio = w / h
                area = w * h
                
                # Number plates typically have aspect ratio between 2:1 and 5:1
                if 2.0 <= aspect_ratio <= 5.0 and area > 1000:
                    # Extract region
                    plate_region = img[y:y+h, x:x+w]
                    plate_candidates.append((plate_region, (x, y, w, h)))
            
            return plate_candidates
        
        except Exception as e:
            print(f"Region detection failed: {e}")
            return [(cv2.imread(image_path), (0, 0, 0, 0))]
    
    def is_valid_number_plate(self, text):
        """Enhanced number plate validation with multiple patterns"""
        if not text or len(text.strip()) < 4:
            return False
        
        # Clean text
        clean_text = re.sub(r'[^A-Za-z0-9]', '', text.upper())
        
        if len(clean_text) < 4:
            return False
        
        # Multiple validation patterns
        patterns = [
            # Indian patterns
            r'^[A-Z]{2}\d{2}[A-Z]{1,2}\d{4}$',  # KA01AB1234
            r'^[A-Z]{2}\d{2}[A-Z]\d{4}$',       # KA01A1234
            r'^[A-Z]{3}\d{4}$',                  # KAR1234
            
            # International patterns
            r'^[A-Z]{3}\d{3,4}$',                # ABC123/ABC1234
            r'^[A-Z]{2,3}\d{2,4}[A-Z]{0,3}$',   # Generic pattern
            r'^\d{2,3}[A-Z]{2,3}\d{2,4}$',      # 12AB1234
        ]
        
        for pattern in patterns:
            if re.match(pattern, clean_text):
                return True
        
        # Flexible validation: must have both letters and numbers
        has_letters = any(c.isalpha() for c in clean_text)
        has_numbers = any(c.isdigit() for c in clean_text)
        reasonable_length = 5 <= len(clean_text) <= 12
        
        return has_letters and has_numbers and reasonable_length
    
    def detect_text_multiple_methods(self, image_or_path):
        """Try multiple OCR methods and return best result"""
        results = []
        
        # Method 1: EasyOCR with different preprocessing
        for method in ['original', 'grayscale_enhanced', 'adaptive_threshold']:
            try:
                if isinstance(image_or_path, str):
                    # File path
                    processed_img = self.preprocess_image(image_or_path, method)
                    temp_path = f"temp_{method}.jpg"
                    cv2.imwrite(temp_path, processed_img)
                    ocr_results = self.easyocr_reader.readtext(temp_path)
                    os.remove(temp_path)
                else:
                    # Image array
                    ocr_results = self.easyocr_reader.readtext(image_or_path)
                
                for (bbox, text, confidence) in ocr_results:
                    if confidence > 0.3 and self.is_valid_number_plate(text):
                        clean_text = re.sub(r'[^A-Za-z0-9]', '', text.upper())
                        results.append((clean_text, confidence * 0.9, f'easyocr_{method}'))
            
            except Exception as e:
                continue
        
        # Method 2: Tesseract (if available)
        try:
            if isinstance(image_or_path, str):
                img = cv2.imread(image_or_path)
            else:
                img = image_or_path
            
            # Try different Tesseract configurations
            configs = [
                '--psm 8 -c tessedit_char_whitelist=ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789',
                '--psm 7 -c tessedit_char_whitelist=ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789',
                '--psm 6'
            ]
            
            for config in configs:
                try:
                    text = pytesseract.image_to_string(img, config=config).strip()
                    if text and self.is_valid_number_plate(text):
                        clean_text = re.sub(r'[^A-Za-z0-9]', '', text.upper())
                        results.append((clean_text, 0.7, 'tesseract'))
                        break
                except:
                    continue
        
        except ImportError:
            pass  # Tesseract not available
        except Exception:
            pass
        
        # Return best result
        if results:
            # Sort by confidence
            results.sort(key=lambda x: x[1], reverse=True)
            return results[0][0]
        
        return None
    
    def detect_number_plate_enhanced(self, img_path):
        """Enhanced number plate detection with multiple approaches"""
        try:
            print(f"    🔍 Analyzing image: {os.path.basename(img_path)}")
            
            # Approach 1: Direct OCR on full image
            direct_result = self.detect_text_multiple_methods(img_path)
            if direct_result:
                print(f"    ✓ Direct detection: {direct_result}")
                return direct_result
            
            # Approach 2: Region-based detection
            print("    📍 Trying region-based detection...")
            plate_regions = self.detect_plate_regions_yolo(img_path)
            
            for i, (region, bbox) in enumerate(plate_regions[:3]):  # Try top 3 regions
                if region.size > 0:
                    region_result = self.detect_text_multiple_methods(region)
                    if region_result:
                        print(f"    ✓ Region {i+1} detection: {region_result}")
                        return region_result
            
            # Approach 3: Try with extreme preprocessing
            print("    🔧 Trying enhanced preprocessing...")
            for method in ['morphological', 'edge_enhanced', 'brightness_contrast']:
                processed_img = self.preprocess_image(img_path, method)
                temp_path = f"temp_extreme_{method}.jpg"
                cv2.imwrite(temp_path, processed_img)
                
                extreme_result = self.detect_text_multiple_methods(temp_path)
                os.remove(temp_path)
                
                if extreme_result:
                    print(f"    ✓ Enhanced preprocessing ({method}): {extreme_result}")
                    return extreme_result
            
            print("    ✗ No valid number plate detected")
            return None
            
        except Exception as e:
            print(f"    ✗ Detection error: {str(e)}")
            return None

def sanitize_filename(text):
    """Convert number plate text to valid filename/folder name"""
    clean = re.sub(r'[^A-Za-z0-9]', '', text.upper())
    return clean if clean else f"UNKNOWN_{datetime.now().strftime('%Y%m%d_%H%M%S')}"

def process_car_images_enhanced(input_folder="carimages", confidence_threshold=0.3):
    """
    Enhanced processing with better accuracy
    """
    print(f"🚗 Enhanced Number Plate Detection System")
    print(f"📁 Processing folder: {input_folder}")
    print("=" * 60)
    
    # Check if input folder exists
    if not os.path.exists(input_folder):
        print(f"❌ Error: Folder '{input_folder}' not found!")
        return
    
    # Initialize enhanced detector
    detector = EnhancedNumberPlateDetector(['en'])
    
    # Get image files
    supported_extensions = ('.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.webp')
    image_files = [f for f in os.listdir(input_folder) 
                   if f.lower().endswith(supported_extensions)]
    
    if not image_files:
        print(f"❌ No image files found in '{input_folder}' folder!")
        return
    
    print(f"📊 Found {len(image_files)} image files to process")
    print("-" * 60)
    
    # Processing statistics
    processed_count = 0
    failed_count = 0
    detection_details = []
    
    # Process each image
    for i, image_name in enumerate(image_files, 1):
        image_path = os.path.join(input_folder, image_name)
        
        print(f"\n[{i}/{len(image_files)}] 📷 Processing: {image_name}")
        
        # Enhanced detection
        number_plate = detector.detect_number_plate_enhanced(image_path)
        
        if number_plate:
            # Create folder and organize
            folder_name = sanitize_filename(number_plate)
            plate_folder = os.path.join(input_folder, folder_name)
            os.makedirs(plate_folder, exist_ok=True)
            
            # File handling
            file_extension = os.path.splitext(image_name)[1]
            new_image_name = f"{folder_name}{file_extension}"
            dest_path = os.path.join(plate_folder, new_image_name)
            
            # Handle duplicates
            counter = 1
            original_dest = dest_path
            while os.path.exists(dest_path):
                name_without_ext = os.path.splitext(original_dest)[0]
                dest_path = f"{name_without_ext}_{counter}{file_extension}"
                counter += 1
            
            # Copy file
            try:
                shutil.copy2(image_path, dest_path)
                print(f"    ✅ SUCCESS: Detected '{number_plate}'")
                print(f"    📁 Saved to: {os.path.relpath(dest_path)}")
                processed_count += 1
                detection_details.append((image_name, number_plate, "SUCCESS"))
            except Exception as e:
                print(f"    ❌ Copy error: {str(e)}")
                failed_count += 1
                detection_details.append((image_name, "COPY_ERROR", "FAILED"))
        else:
            print(f"    ❌ FAILED: No number plate detected")
            failed_count += 1
            detection_details.append((image_name, "NOT_DETECTED", "FAILED"))
    
    # Final report
    print("\n" + "=" * 60)
    print("📊 ENHANCED PROCESSING COMPLETE")
    print("=" * 60)
    print(f"📷 Total images processed: {len(image_files)}")
    print(f"✅ Successfully organized: {processed_count}")
    print(f"❌ Failed to process: {failed_count}")
    print(f"📈 Success rate: {(processed_count/len(image_files)*100):.1f}%")
    
    # Detailed breakdown
    print("\n📋 Detailed Results:")
    print("-" * 40)
    for image_name, result, status in detection_details:
        status_icon = "✅" if status == "SUCCESS" else "❌"
        print(f"{status_icon} {image_name}: {result}")
    
    if processed_count > 0:
        print(f"\n🎉 Successfully organized images are in subfolders within '{input_folder}'")
    
    # Recommendations for failed images
    if failed_count > 0:
        print(f"\n💡 Recommendations to improve accuracy:")
        print("   • Ensure images have clear, visible number plates")
        print("   • Check if plates are not too blurry or at extreme angles")
        print("   • Verify adequate lighting and contrast")
        print("   • Consider manual cropping of problem images")

def main():
    """Enhanced main function"""
    print("🚗 Enhanced Car Number Plate Detection System v2.0")
    print("🎯 Designed for Higher Accuracy")
    print("=" * 55)
    
    while True:
        print("\n🔧 Choose processing option:")
        print("1. 📁 Process 'carimages' folder (Enhanced)")
        print("2. 📂 Specify custom folder path")
        print("3. 📊 Create sample folder structure")
        print("4. 🚪 Exit")
        
        choice = input("\n➤ Enter your choice (1-4): ").strip()
        
        if choice == '1':
            process_car_images_enhanced("carimages")
            
        elif choice == '2':
            folder_path = input("📁 Enter folder path: ").strip().strip('"\'')
            if folder_path:
                process_car_images_enhanced(folder_path)
            else:
                print("❌ Invalid folder path!")
                
        elif choice == '3':
            base_folder = "carimages"
            if not os.path.exists(base_folder):
                os.makedirs(base_folder)
                print(f"✅ Created folder: {base_folder}")
                print("📋 Add your car images to this folder and run option 1")
            else:
                print("📁 Folder 'carimages' already exists!")
                
        elif choice == '4':
            print("👋 Thank you for using Enhanced Number Plate Detection!")
            break
            
        else:
            print("❌ Invalid choice. Please enter 1-4.")
        
        input("\n⏸️  Press Enter to continue...")

if __name__ == "__main__":
    # Dependency check
    missing_deps = []
    
    try:
        import easyocr
    except ImportError:
        missing_deps.append("easyocr")
    
    try:
        import cv2
    except ImportError:
        missing_deps.append("opencv-python")
    
    try:
        import pytesseract
        print("✅ Tesseract available for additional accuracy")
    except ImportError:
        print("ℹ️  Tesseract not available (optional)")
    
    if missing_deps:
        print(f"❌ Missing dependencies: {', '.join(missing_deps)}")
        print("📦 Install with: pip install " + " ".join(missing_deps))
        exit(1)
    
    main()
