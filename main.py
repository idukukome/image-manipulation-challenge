import cv2

# Load image
img = cv2.imread("example (2).jpg")

(h, w) = img.shape[:2]
center = (w // 2, h // 2)

angle = -2
matrix = cv2.getRotationMatrix2D(center, angle, 1.0)
rotated = cv2.warpAffine(img, matrix, (w, h))

# -----------------------------
# 2. Adjust brightness
# -----------------------------
# alpha controls contrast, beta controls brightness
alpha = 1.0   # keep contrast same
beta = 40     # increase brightness (0–100 is typical)

brightened = cv2.convertScaleAbs(rotated, alpha=alpha, beta=beta)

# Example crop region (y1:y2, x1:x2)
y1, y2 = 100, 700
x1, x2 = 200, 800
cropped = brightened[y1:y2, x1:x2]

cv2.imwrite("output.jpg", cropped)

print("Image processed successfully!")
