
import cv2
import numpy as np

# قراءة الصورة وتحويلها إلى grayscale
img = cv2.imread("image.jpg", 0)

secret = "101010101010"

def encode_image(image, secret):
    flat = image.flatten()

    for i in range(len(secret)):
        flat[i] = (flat[i] & 254) | int(secret[i])

    return flat.reshape(image.shape)

encoded = encode_image(img, secret)

cv2.imwrite("encoded.png", encoded)

print("Encoding Done ✔")