import numpy as np
import cv2

# Membaca gambar langsung dari file
image = cv2.imread("spongebob.jpeg")
cv2.imshow("Original", image)

# Geser gambar 25 piksel ke kanan dan 50 piksel ke bawah
M = np.float32([[1, 0, 25], [0, 1, 50]])
shifted = cv2.warpAffine(image, M, (image.shape[1], image.shape[0]))
cv2.imshow("Shifted Down and Right", shifted)

# Geser gambar 50 piksel ke kiri dan 90 piksel ke atas
M = np.float32([[1, 0, -50], [0, 1, -90]])
shifted = cv2.warpAffine(image, M, (image.shape[1], image.shape[0]))
cv2.imshow("Shifted Up and Left", shifted)

cv2.waitKey(0)
cv2.destroyAllWindows()
