import cv2
import numpy as np

# Baca gambar
image = cv2.imread("spongebob.jpeg")

# Konversi ke grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
cv2.imshow("Grayscale Image", gray)

# Hitung histogram (256 bin, range 0-255)
hist = cv2.calcHist([gray], [0], None, [256], [0, 256])

# Buat gambar kosong untuk menampilkan histogram
hist_image = np.zeros((300, 512), dtype=np.uint8)

# Normalisasi histogram agar sesuai tinggi gambar
cv2.normalize(hist, hist, 0, 300, cv2.NORM_MINMAX)

# Gambarkan histogram ke dalam gambar
for x, y in enumerate(hist):
    cv2.line(hist_image, (2*x, 300), (2*x, 300 - int(y)), 255)

cv2.imshow("Histogram", hist_image)
cv2.waitKey(0)
cv2.destroyAllWindows()
