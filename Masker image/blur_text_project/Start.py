import cv2
import numpy as np
import os
print(os.path.exists("frozen_east_text_detection.pb")) #frozen_east_text_detection.pb
print(os.path.getsize("frozen_east_text_detection.pb"))


# Load image
image_path = 'T1.jpeg'
image = cv2.imread(image_path)
orig_image = image.copy()
(H, W) = image.shape[:2]

# Load pre-trained EAST text detector
net = cv2.dnn.readNet('frozen_east_text_detection.pb')

# Set new width and height to multiple of 32
newW, newH = (W // 32) * 32, (H // 32) * 32
rW, rH = W / float(newW), H / float(newH)

# Resize image and prepare blob
resized = cv2.resize(image, (newW, newH))
blob = cv2.dnn.blobFromImage(resized, 1.0, (newW, newH),
                             (123.68, 116.78, 103.94), swapRB=True, crop=False)
net.setInput(blob)

# Define output layers
layerNames = [
    "feature_fusion/Conv_7/Sigmoid",
    "feature_fusion/concat_3"
]

(scores, geometry) = net.forward(layerNames)

# Decode bounding boxes
def decode_predictions(scores, geometry, confThreshold=0.5):
    (numRows, numCols) = scores.shape[2:4]
    rects, confidences = [], []

    for y in range(numRows):
        scoresData = scores[0, 0, y]
        xData0 = geometry[0, 0, y]
        xData1 = geometry[0, 1, y]
        xData2 = geometry[0, 2, y]
        xData3 = geometry[0, 3, y]
        anglesData = geometry[0, 4, y]

        for x in range(numCols):
            if scoresData[x] < confThreshold:
                continue

            offsetX, offsetY = x * 4.0, y * 4.0
            angle = anglesData[x]
            cos, sin = np.cos(angle), np.sin(angle)

            h = xData0[x] + xData2[x]
            w = xData1[x] + xData3[x]

            endX = int(offsetX + (cos * xData1[x]) + (sin * xData2[x]))
            endY = int(offsetY - (sin * xData1[x]) + (cos * xData2[x]))
            startX = int(endX - w)
            startY = int(endY - h)

            rects.append((startX, startY, endX, endY))
            confidences.append(scoresData[x])

    return (rects, confidences)

# Decode detected text regions
(rects, confidences) = decode_predictions(scores, geometry)

# Apply Non-Max Suppression to suppress overlapping boxes
indices = cv2.dnn.NMSBoxes(rects, confidences, 0.5, 0.4)

# Blur detected text areas
count = 0
for i in indices:
    (startX, startY, endX, endY) = rects[i[0]]

    # Scale coords back to original image size
    startX = int(startX * rW)
    startY = int(startY * rH)
    endX = int(endX * rW)
    endY = int(endY * rH)

    # Bound check
    startX, startY = max(0, startX), max(0, startY)
    endX, endY = min(W-1, endX), min(H-1, endY)

    # Blur the text region only
    roi = orig_image[startY:endY, startX:endX]
    if roi.shape[0] > 0 and roi.shape[1] > 0:
        blur = cv2.GaussianBlur(roi, (55, 55), 0)
        orig_image[startY:endY, startX:endX] = blur
        count += 1

# Save the final image
cv2.imwrite("T1_22072025.jpeg", orig_image)

print(f"✅ Blurred {count} text regions, image saved as 'final_text_blurred.jpg'")


