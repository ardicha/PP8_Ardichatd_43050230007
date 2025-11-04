import cv2

# Baca gambar langsung dari file
image = cv2.imread("spongebob.jpeg")
cv2.imshow("Original", image)

# Flip secara horizontal (kiri ↔ kanan)
flipped = cv2.flip(image, 1)
cv2.imshow("Flipped Horizontally", flipped)

# Flip secara vertikal (atas ↕ bawah)
flipped = cv2.flip(image, 0)
cv2.imshow("Flipped Vertically", flipped)

# Flip secara horizontal dan vertikal sekaligus
flipped = cv2.flip(image, -1)
cv2.imshow("Flipped Horizontally & Vertically", flipped)

cv2.waitKey(0)
cv2.destroyAllWindows()
