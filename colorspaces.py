import numpy as np
import cv2

# Membaca gambar langsung dari file
image = cv2.imread("spongebob.jpeg")
cv2.imshow("Original", image)

# Konversi ke Grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
cv2.imshow("Grayscale", gray)

# Konversi ke HSV (Hue, Saturation, Value)
hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
cv2.imshow("HSV", hsv)

# Konversi ke L*a*b* (persepsi warna seperti manusia)
lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)
cv2.imshow("L*a*b*", lab)

cv2.waitKey(0)
cv2.destroyAllWindows()
