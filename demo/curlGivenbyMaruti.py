
import requests

# API endpoint & token
url = "https://maruti-vision-api-himan-ghbmd5eug0cca2ce.centralindia-01.azurewebsites.net/upload"
headers = {
    "Authorization": "Bearer e9f4a87b6c4d8b2e4053a1f39bfa7f4a9a2b3f775b65d9e5ff43cd1e784e8c0b"
}

# File path
file_path = r"C:/Users/amit/Desktop/demo/T2.jpg"

# Open file and send
with open(file_path, "rb") as f:
    files = {
        "file": ("image.jpg", f, "image/jpeg")   # matches curl: filename=image.jpg; type=image/jpeg
    }
    response = requests.post(url, headers=headers, files=files)

# Print results
print("Status Code:", response.status_code)
try:
    print("Response JSON:", response.json())
except Exception:
    print("Response Text:", response.text)
