"""
Vision API Client Demo
=====================

This Python demo shows how to use the Vision API /upload endpoint for image authenticity detection.

OUTPUT JSON FORMAT:
==================
The API returns a JSON response with the following structure:

{
    "is_real": true/false,    # Boolean: true if image is a real photograph, false if recaptured
    "status": "completed"     # String: Processing status indicator
}

Example responses:
- Real image: {"is_real": true, "status": "completed"}
- Recaptured image: {"is_real": false, "status": "completed"}
- Error: {"error": "API call failed with status 401"}

"""

import requests

# Hardcoded API configuration
api_url = "https://maruti-vision-api-himan-ghbmd5eug0cca2ce.centralindia-01.azurewebsites.net/upload"
api_token = "e9f4a87b6c4d8b2e4053a1f39bfa7f4a9a2b3f775b65d9e5ff43cd1e784e8c0b"

def analyze_image(image_path):
    """
    Analyze a single image for authenticity detection.
    
    Args:
        image_path (str): Path to the image file to analyze
        
    Returns:
        dict: JSON response containing:
            - is_real (bool): True if real photograph, False if recaptured image
            - status (str): Processing status ("completed" for successful analysis)
            - error (str): Error message if request failed (only present on errors)
    
    Example Returns:
        Success: {"is_real": True, "status": "completed"}
        Error: {"error": "API call failed with status 401"}
    """
    
    # Prepare headers
    headers = {
        'Authorization': f'Bearer {api_token}'
    }
    
    # Open and send the image file
    with open(image_path, 'rb') as image_file:
        files = {
            'file': ('image.jpg', image_file, 'image/jpeg')
        }
        
        # Make the API request
        response = requests.post(api_url, headers=headers, files=files)
        
        # Parse response
        if response.status_code == 200:
            result = response.json()
            return result
        else:
            return {"error": f"API call failed with status {response.status_code}"}


def demo_usage():
    """
    Demo showing how to use the image analysis function.
    """
    print("=== Vision API Demo ===")
    
    # Path to your test image
    image_path = "T1.jpeg" #Change this to the path of your test image

    # Analyze the image
    result = analyze_image(image_path)
    
    # Display results
    if "error" in result:
        print(f"Error: {result['error']}")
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



"""
USAGE IN OTHER LANGUAGES: NOTE: These are just sample code snippets not tested
==========================

JAVA Example (using OkHttp):
---------------------------
// Add dependency: implementation 'com.squareup.okhttp3:okhttp:4.9.3'
// 
// OkHttpClient client = new OkHttpClient();
// 
// RequestBody fileBody = RequestBody.create(
//     MediaType.parse("image/jpeg"), 
//     new File("path/to/image.jpg")
// );
// 
// RequestBody requestBody = new MultipartBody.Builder()
//     .setType(MultipartBody.FORM)
//     .addFormDataPart("file", "image.jpg", fileBody)
//     .build();
// 
// Request request = new Request.Builder()
//     .url("https://maruti-vision-api-himan-ghbmd5eug0cca2ce.centralindia-01.azurewebsites.net/upload")
//     .addHeader("Authorization", "Bearer " + apiToken)
//     .post(requestBody)
//     .build();
// 
// Response response = client.newCall(request).execute();
// String jsonResponse = response.body().string();
// 
// // Parse JSON response
// JSONObject result = new JSONObject(jsonResponse);
// boolean isReal = result.getBoolean("is_real");
// String status = result.getString("status");

JAVASCRIPT Example (using fetch):
---------------------------------
// const formData = new FormData();
// const fileInput = document.getElementById('imageFile'); // HTML file input
// formData.append('file', fileInput.files[0]);
// 
// fetch('https://maruti-vision-api-himan-ghbmd5eug0cca2ce.centralindia-01.azurewebsites.net/upload', {
//     method: 'POST',
//     headers: {
//         'Authorization': 'Bearer ' + apiToken
//     },
//     body: formData
// })
// .then(response => response.json())
// .then(data => {
//     if (data.error) {
//         console.error('Error:', data.error);
//     } else {
//         console.log('Is Real:', data.is_real);
//         console.log('Status:', data.status);
//         
//         if (data.is_real) {
//             console.log('✅ Real photograph detected');
//         } else {
//             console.log('⚠️ Recaptured image detected');
//         }
//     }
// })
// .catch(error => {
//     console.error('Request failed:', error);
// });

JavaScript (Node.js with form-data):
------------------------------------
// npm install form-data axios
// 
// const FormData = require('form-data');
// const fs = require('fs');
// const axios = require('axios');
// 
// const form = new FormData();
// form.append('file', fs.createReadStream('path/to/image.jpg'));
// 
// axios.post('https://maruti-vision-api-himan-ghbmd5eug0cca2ce.centralindia-01.azurewebsites.net/upload', form, {
//     headers: {
//         'Authorization': 'Bearer ' + apiToken,
//         ...form.getHeaders()
//     }
// })
// .then(response => {
//     const result = response.data;
//     console.log('Is Real:', result.is_real);
//     console.log('Status:', result.status);
// })
// .catch(error => {
//     console.error('Error:', error.response?.data || error.message);
// });

"""