import cv2
import numpy as np

# Baca gambar
image = cv2.imread("spongebob.jpeg")
cv2.imshow("Original", image)

# === Resize berdasarkan lebar (width) ===
r = 150.0 / image.shape[1]  # Rasio perbandingan lebar
dim = (150, int(image.shape[0] * r))  # Hitung tinggi baru berdasarkan rasio
resized = cv2.resize(image, dim, interpolation=cv2.INTER_AREA)
cv2.imshow("Resized (Width = 150)", resized)

# === Resize berdasarkan tinggi (height) ===
r = 50.0 / image.shape[0]  # Rasio perbandingan tinggi
dim = (int(image.shape[1] * r), 50)  # Hitung lebar baru
resized = cv2.resize(image, dim, interpolation=cv2.INTER_AREA)
cv2.imshow("Resized (Height = 50)", resized)

cv2.waitKey(0)
cv2.destroyAllWindows()