
# import cv2
# import easyocr
# import numpy as np
# from datetime import datetime
# import matplotlib.pyplot as plt

# class TextDetectorEasyOCR:
#     def __init__(self, languages=['en']):
#         """Initialize EasyOCR reader"""
#         self.reader = easyocr.Reader(languages, gpu=True)  # Set gpu=False if no GPU
    
#     def detect_text_from_image(self, image_path):
#         """Extract text from image file using EasyOCR"""
#         try:
#             results = self.reader.readtext(image_path)
            
#             detected_texts = []
#             for (bbox, text, confidence) in results:
#                 if confidence > 0.5:  # Filter low confidence results
#                     detected_texts.append(f"{text} (confidence: {confidence:.2f})")
            
#             return '\n'.join(detected_texts) if detected_texts else None
#         except Exception as e:
#             print(f'EasyOCR processing failed: {str(e)}')
#             return None
    
#     def detect_text_from_frame(self, frame):
#         """Extract text from camera frame using EasyOCR"""
#         try:
#             results = self.reader.readtext(frame)
            
#             detected_texts = []
#             for (bbox, text, confidence) in results:
#                 if confidence > 0.5:
#                     detected_texts.append(text)
            
#             return detected_texts
#         except Exception as e:
#             print(f'Frame OCR failed: {str(e)}')
#             return []
    
#     def draw_text_boxes(self, frame, results):
#         """Draw bounding boxes around detected text"""
#         for (bbox, text, confidence) in results:
#             if confidence > 0.5:
#                 # Convert bbox to integer coordinates
#                 bbox = np.array(bbox).astype(int)
#                 cv2.polylines(frame, [bbox], True, (0, 255, 0), 2)
#                 cv2.putText(frame, text, tuple(bbox[0]), 
#                            cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 0, 0), 2)
#         return frame

# def camera_text_detection_easyocr():
#     """Main function for camera-based text detection with EasyOCR"""
#     detector = TextDetectorEasyOCR(['en'])  # Add more languages as needed
#     camera = cv2.VideoCapture(0)
    
#     if not camera.isOpened():
#         print("Error: Could not open camera")
#         return
    
#     print("Camera started. Press:")
#     print("SPACE - Capture and analyze text")
#     print("'r' - Real-time text detection (toggle)")
#     print("'q' - Quit")
    
#     real_time_mode = False
    
#     while True:
#         ret, frame = camera.read()
#         if not ret:
#             break
        
#         display_frame = frame.copy()
        
#         # Real-time text detection
#         if real_time_mode:
#             results = detector.reader.readtext(frame)
#             display_frame = detector.draw_text_boxes(display_frame, results)
#             cv2.putText(display_frame, "Real-time Mode: ON", (10, 30), 
#                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
#         cv2.imshow('EasyOCR Text Detection', display_frame)
#         key = cv2.waitKey(1) & 0xFF
        
#         if key == ord(' '):
#             # Capture and save image
#             timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
#             filename = f"captured_image_{timestamp}.jpg"
#             cv2.imwrite(filename, frame)
            
#             print(f"\nImage saved as: {filename}")
#             print("Processing with EasyOCR...")
            
#             # Detect text
#             detected_text = detector.detect_text_from_image(filename)
            
#             if detected_text:
#                 print("=" * 50)
#                 print("DETECTED TEXT:")
#                 print("=" * 50)
#                 print(detected_text)
#                 print("=" * 50)
#             else:
#                 print("No text detected")
        
#         elif key == ord('r'):
#             real_time_mode = not real_time_mode
#             print(f"Real-time mode: {'ON' if real_time_mode else 'OFF'}")
        
#         elif key == ord('q'):
#             break
    
#     camera.release()
#     cv2.destroyAllWindows()



import cv2
import easyocr
import numpy as np
from datetime import datetime
import matplotlib.pyplot as plt
import os
import sys

class TextDetectorEasyOCR:
    def __init__(self, languages=['en']):
        """Initialize EasyOCR reader"""
        print("Initializing EasyOCR... This may take a moment on first run.")
        self.reader = easyocr.Reader(languages, gpu=False)  # Set gpu=True if you have NVIDIA GPU
        print("EasyOCR initialized successfully!")
    
    def detect_text_from_image(self, image_path):
        """Extract text from image file using EasyOCR"""
        try:
            results = self.reader.readtext(image_path)
            
            detected_texts = []
            for (bbox, text, confidence) in results:
                if confidence > 0.5:  # Filter low confidence results
                    detected_texts.append(f"{text} (confidence: {confidence:.2f})")
            
            return '\n'.join(detected_texts) if detected_texts else None
        except Exception as e:
            print(f'EasyOCR processing failed: {str(e)}')
            return None
    
    def detect_text_from_frame(self, frame):
        """Extract text from camera frame using EasyOCR"""
        try:
            results = self.reader.readtext(frame)
            
            detected_texts = []
            for (bbox, text, confidence) in results:
                if confidence > 0.5:
                    detected_texts.append(text)
            
            return detected_texts
        except Exception as e:
            print(f'Frame OCR failed: {str(e)}')
            return []
    
    def draw_text_boxes(self, frame, results):
        """Draw bounding boxes around detected text"""
        for (bbox, text, confidence) in results:
            if confidence > 0.5:
                # Convert bbox to integer coordinates
                bbox = np.array(bbox).astype(int)
                cv2.polylines(frame, [bbox], True, (0, 255, 0), 2)
                cv2.putText(frame, text, tuple(bbox[0]), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 0, 0), 2)
        return frame

def camera_text_detection_easyocr():
    """Main function for camera-based text detection with EasyOCR"""
    detector = TextDetectorEasyOCR(['en'])  # Add more languages as needed
    camera = cv2.VideoCapture(0)
    
    if not camera.isOpened():
        print("Error: Could not open camera")
        return
    
    print("Camera started. Press:")
    print("SPACE - Capture and analyze text")
    print("'r' - Real-time text detection (toggle)")
    print("'q' - Quit")
    
    real_time_mode = False
    
    while True:
        ret, frame = camera.read()
        if not ret:
            break
        
        display_frame = frame.copy()
        
        # Real-time text detection
        if real_time_mode:
            results = detector.reader.readtext(frame)
            display_frame = detector.draw_text_boxes(display_frame, results)
            cv2.putText(display_frame, "Real-time Mode: ON", (10, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        cv2.imshow('EasyOCR Text Detection', display_frame)
        key = cv2.waitKey(1) & 0xFF
        
        if key == ord(' '):
            # Capture and save image
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"captured_image_{timestamp}.jpg"
            cv2.imwrite(filename, frame)
            
            print(f"\nImage saved as: {filename}")
            print("Processing with EasyOCR...")
            
            # Detect text
            detected_text = detector.detect_text_from_image(filename)
            
            if detected_text:
                print("=" * 50)
                print("DETECTED TEXT:")
                print("=" * 50)
                print(detected_text)
                print("=" * 50)
            else:
                print("No text detected")
        
        elif key == ord('r'):
            real_time_mode = not real_time_mode
            print(f"Real-time mode: {'ON' if real_time_mode else 'OFF'}")
        
        elif key == ord('q'):
            break
    
    camera.release()
    cv2.destroyAllWindows()

def process_existing_image():
    """Process an existing image file"""
    detector = TextDetectorEasyOCR(['en'])
    
    # Specify your image path here
    image_path = input("Enter the full path to your image file: ").strip().replace('"', '')
    
    if not os.path.exists(image_path):
        print(f"Error: File '{image_path}' not found!")
        return
    
    print(f"Processing image: {os.path.basename(image_path)}")
    detected_text = detector.detect_text_from_image(image_path)
    
    if detected_text:
        print("=" * 50)
        print("DETECTED TEXT:")
        print("=" * 50)
        print(detected_text)
        print("=" * 50)
    else:
        print("No text detected")

def select_and_process_image():
    """Select image file using file dialog and process it"""
    try:
        import tkinter as tk
        from tkinter import filedialog
        
        # Hide main tkinter window
        root = tk.Tk()
        root.withdraw()
        
        # Open file dialog
        file_path = filedialog.askopenfilename(
            title="Select Image File",
            filetypes=[
                ("Image files", "*.jpg *.jpeg *.png *.bmp *.tiff"),
                ("All files", "*.*")
            ]
        )
        
        if file_path:
            detector = TextDetectorEasyOCR(['en'])
            print(f"Processing: {os.path.basename(file_path)}")
            
            detected_text = detector.detect_text_from_image(file_path)
            
            if detected_text:
                print("=" * 50)
                print("DETECTED TEXT:")
                print("=" * 50)
                print(detected_text)
                print("=" * 50)
            else:
                print("No text detected")
        else:
            print("No file selected")
            
    except ImportError:
        print("Tkinter not available. Use option 2 instead.")

def process_multiple_images():
    """Process multiple images from a folder"""
    detector = TextDetectorEasyOCR(['en'])
    
    folder_path = input("Enter folder path containing images: ").strip().replace('"', '')
    
    if not os.path.exists(folder_path):
        print(f"Error: Folder '{folder_path}' not found!")
        return
    
    # Supported image extensions
    image_extensions = ('.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.gif')
    
    image_files = [f for f in os.listdir(folder_path) 
                   if f.lower().endswith(image_extensions)]
    
    if not image_files:
        print("No image files found in the specified folder.")
        return
    
    print(f"Found {len(image_files)} image files. Processing...")
    
    for i, filename in enumerate(image_files, 1):
        image_path = os.path.join(folder_path, filename)
        print(f"\n[{i}/{len(image_files)}] Processing: {filename}")
        
        detected_text = detector.detect_text_from_image(image_path)
        
        if detected_text:
            print(f"Text found in {filename}:")
            print("-" * 30)
            print(detected_text)
            print("-" * 30)
        else:
            print(f"No text detected in {filename}")

def show_menu():
    """Display main menu"""
    print("\n" + "="*60)
    print("           EASYOCR TEXT DETECTION TOOL")
    print("="*60)
    print("Choose an option:")
    print("1. Camera Text Detection (Real-time)")
    print("2. Process Single Image File (Manual Path)")
    print("3. Process Single Image File (File Dialog)")
    print("4. Process Multiple Images from Folder")
    print("5. Exit")
    print("="*60)

def main():
    """Main function with menu system"""
    # Check if image path provided as command line argument
    if len(sys.argv) > 1:
        image_path = sys.argv[1]
        if os.path.exists(image_path):
            detector = TextDetectorEasyOCR(['en'])
            print(f"Processing: {image_path}")
            detected_text = detector.detect_text_from_image(image_path)
            
            if detected_text:
                print("DETECTED TEXT:")
                print(detected_text)
            else:
                print("No text detected")
            return
        else:
            print(f"File not found: {image_path}")
            return
    
    # Interactive menu
    while True:
        show_menu()
        choice = input("Enter your choice (1-5): ").strip()
        
        if choice == '1':
            print("\nStarting camera text detection...")
            camera_text_detection_easyocr()
            
        elif choice == '2':
            print("\nProcess existing image file:")
            process_existing_image()
            
        elif choice == '3':
            print("\nSelect image file...")
            select_and_process_image()
            
        elif choice == '4':
            print("\nProcess multiple images:")
            process_multiple_images()
            
        elif choice == '5':
            print("Goodbye!")
            break
            
        else:
            print("Invalid choice. Please enter 1-5.")
        
        input("\nPress Enter to continue...")

def install_requirements():
    """Install required packages"""
    packages = [
        'easyocr',
        'opencv-python',
        'numpy',
        'matplotlib'
    ]
    
    print("Installing required packages...")
    for package in packages:
        try:
            import subprocess
            subprocess.check_call([sys.executable, '-m', 'pip', 'install', package])
            print(f"✓ {package} installed successfully")
        except Exception as e:
            print(f"✗ Failed to install {package}: {e}")

if __name__ == "__main__":
    print("EasyOCR Text Detection Tool")
    print("=" * 40)
    
    # Check if packages are installed
    try:
        import cv2
        import easyocr
        import numpy as np
        import matplotlib.pyplot as plt
        print("✓ All required packages are installed")
    except ImportError as e:
        print(f"✗ Missing package: {e}")
        install_choice = input("Do you want to install missing packages? (y/n): ")
        if install_choice.lower() == 'y':
            install_requirements()
        else:
            print("Please install required packages manually:")
            print("pip install easyocr opencv-python numpy matplotlib")
            sys.exit(1)
    
    # Run main program
    main()
