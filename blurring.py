import cv2
import numpy as np

# === 1. Membaca gambar langsung ===
image = cv2.imread("spongebob.jpeg")  # ubah ke nama file kamu
cv2.imshow("Original", image)

# === 2. Average Blur ===
avg_blur = np.hstack([
    cv2.blur(image, (3, 3)),
    cv2.blur(image, (5, 5)),
    cv2.blur(image, (7, 7))
])
cv2.imshow("Average Blur (3x3, 5x5, 7x7)", avg_blur)

# === 3. Gaussian Blur ===
gaussian_blur = np.hstack([
    cv2.GaussianBlur(image, (3, 3), 0),
    cv2.GaussianBlur(image, (5, 5), 0),
    cv2.GaussianBlur(image, (7, 7), 0)
])
cv2.imshow("Gaussian Blur (3x3, 5x5, 7x7)", gaussian_blur)

# === 4. Median Blur ===
median_blur = np.hstack([
    cv2.medianBlur(image, 3),
    cv2.medianBlur(image, 5),
    cv2.medianBlur(image, 7)
])
cv2.imshow("Median Blur (3, 5, 7)", median_blur)

# === 5. Bilateral Filter ===
bilateral_blur = np.hstack([
    cv2.bilateralFilter(image, 5, 21, 21),
    cv2.bilateralFilter(image, 7, 31, 31),
    cv2.bilateralFilter(image, 9, 41, 41)
])
cv2.imshow("Bilateral Filter (5,7,9)", bilateral_blur)

cv2.waitKey(0)
cv2.destroyAllWindows()
