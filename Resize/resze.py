import cv2
import imutils
import os

img = cv2.imread("Resize/street.png")

resizedImg = imutils.resize(img, width=150)

os.makedirs("outputs", exist_ok=True)

cv2.imwrite("outputs/resizedImage2.jpg", resizedImg)

print("Image saved successfully!")