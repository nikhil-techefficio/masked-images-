"""
Vision API Client Demo with Payload Debug
=========================================
This Python demo shows how to use the Vision API /upload endpoint
for image authenticity detection, with extra debug printing.
"""

import requests

# Hardcoded API configuration
api_url = "https://maruti-vision-api-himan-ghbmd5eug0cca2ce.centralindia-01.azurewebsites.net/upload"
api_token = "e9f4a87b6c4d8b2e4053a1f39bfa7f4a9a2b3f775b65d9e5ff43cd1e784e8c0b"

def analyze_image(image_path):
    """
    Analyze a single image for authenticity detection.
    """
    headers = {
        'Authorization': f'Bearer {api_token}'
    }

    with open(image_path, 'rb') as image_file:
        files = {
            'file': ('image.jpg', image_file, 'image/jpeg')
        }

        # Debug print payload info (metadata only)
        print("\n=== DEBUG: Payload Preview ===")
        print("API URL:", api_url)
        print("Headers:", headers)
        print("Files (metadata only):", {k: (v[0], v[2]) for k, v in files.items()})
        print("File path being sent:", image_path)
        print("==============================\n")

        response = requests.post(api_url, headers=headers, files=files)

        if response.status_code == 200:
            return response.json()
        else:
            return {"error": f"API call failed with status {response.status_code}", "detail": response.text}


def demo_usage():
    """
    Demo showing how to use the image analysis function.
    """
    print("=== Vision API Demo ===")

    # Path to your test image
    image_path = "C:/Users/amit/Desktop/demo/T2.jpg"  # Change this to your test image path

    # Analyze the image
    result = analyze_image(image_path)

    # Display results
    if "error" in result:
        print(f"Error: {result['error']}")
        if "detail" in result:
            print("Server Response:", result["detail"])
    else:
        is_real = result.get('is_real')
        status = result.get('status')

        print(f"Is Real: {is_real}")
        print(f"Status: {status}")

        if is_real:
            print("✅ This appears to be a real photograph")
        else:
            print("⚠️ This appears to be a recaptured image (photo of screen/print)")


if __name__ == "__main__":
    # Run the demo
    demo_usage()

