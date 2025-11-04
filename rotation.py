import numpy as np
import cv2

# Membaca gambar
image = cv2.imread("spongebob.jpeg")
cv2.imshow("Original", image)

# Mendapatkan ukuran dan titik tengah gambar
(h, w) = image.shape[:2]
center = (w // 2, h // 2)

# Rotasi searah jarum jam sebesar 45 derajat
M = cv2.getRotationMatrix2D(center, 45, 1.0)
rotated = cv2.warpAffine(image, M, (w, h))
cv2.imshow("Rotated by 45 Degrees", rotated)

# Rotasi berlawanan jarum jam sebesar 90 derajat
M = cv2.getRotationMatrix2D(center, -90, 1.0)
rotated = cv2.warpAffine(image, M, (w, h))
cv2.imshow("Rotated by -90 Degrees", rotated)

cv2.waitKey(0)
cv2.destroyAllWindows()
