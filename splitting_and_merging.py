import numpy as np
import cv2

# Membaca gambar langsung
image = cv2.imread("spongebob.jpeg")
cv2.imshow("Original", image)

# Memisahkan channel warna (Blue, Green, Red)
(B, G, R) = cv2.split(image)

# Menampilkan masing-masing channel
cv2.imshow("Red Channel", R)
cv2.imshow("Green Channel", G)
cv2.imshow("Blue Channel", B)
cv2.waitKey(0)

# Menggabungkan kembali channel menjadi satu gambar warna
merged = cv2.merge([B, G, R])
cv2.imshow("Merged Image", merged)
cv2.waitKey(0)
cv2.destroyAllWindows()

# Membuat layer hitam untuk masking
zeros = np.zeros(image.shape[:2], dtype="uint8")

# Menampilkan warna merah, hijau, dan biru secara terpisah dalam bentuk warna aslinya
cv2.imshow("Red", cv2.merge([zeros, zeros, R]))
cv2.imshow("Green", cv2.merge([zeros, G, zeros]))
cv2.imshow("Blue", cv2.merge([B, zeros, zeros]))
cv2.waitKey(0)
cv2.destroyAllWindows()
