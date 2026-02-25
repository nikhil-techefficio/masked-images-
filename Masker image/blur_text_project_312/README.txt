# Blur Text Project (Python 3.12 Compatible)

## 📦 Install Dependencies

1️⃣ Install required Python libraries:

```
pip install -r requirements.txt
```

2️⃣ Install Tesseract OCR (if not already installed):

Download from:
https://github.com/tesseract-ocr/tesseract/releases

During installation, check 'Add to PATH' or set its path inside the script at:

```
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
```

## 📁 Project Structure

```
.
├── blur_text.py
├── requirements.txt
├── README.txt
├── input_images/
│   └── T11.jpg (place your image here)
└── output_images/
    └── blurred_T11.jpg (output will appear here)
```

## 📸 Run the Script

1. Place your image inside `input_images/` with name `T11.jpg`
2. Run:

```
python blur_text.py
```

The output will be saved in `output_images/`

## ✅ Notes
- Python 3.12 compatible
- No paddleocr/easyocr dependencies
- Detects "Maruti Suzuki" text and skips blurring if it appears in blue color