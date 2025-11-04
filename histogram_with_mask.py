import cv2
import numpy as np

# Fungsi untuk membuat histogram 1D OpenCV
def draw_histogram(channel, color_bgr):
    hist = cv2.calcHist([channel], [0], None, [256], [0, 256])
    hist = cv2.normalize(hist, hist, 0, 300, cv2.NORM_MINMAX)
    hist_image = np.zeros((300, 256, 3), dtype=np.uint8)
    for x, y in enumerate(hist):
        cv2.line(hist_image, (x, 300), (x, 300 - int(y)), color_bgr)
    return hist_image

# Baca gambar
image = cv2.imread("spongebob.jpeg")
cv2.imshow("Original", image)

# Pisahkan channel
B, G, R = cv2.split(image)

# Histogram 1D untuk setiap channel
hist_B = draw_histogram(B, (255, 0, 0))
hist_G = draw_histogram(G, (0, 255, 0))
hist_R = draw_histogram(R, (0, 0, 255))

cv2.imshow("Blue Histogram", hist_B)
cv2.imshow("Green Histogram", hist_G)
cv2.imshow("Red Histogram", hist_R)

# Buat mask dan tampilkan
mask = np.zeros(image.shape[:2], dtype="uint8")
cv2.rectangle(mask, (15, 15), (130, 100), 255, -1)
cv2.imshow("Mask", mask)

# Terapkan mask
masked = cv2.bitwise_and(image, image, mask=mask)
cv2.imshow("Masked Image", masked)

# Histogram 1D dengan mask
B_masked = cv2.bitwise_and(B, B, mask=mask)
G_masked = cv2.bitwise_and(G, G, mask=mask)
R_masked = cv2.bitwise_and(R, R, mask=mask)

cv2.imshow("Blue Histogram (Masked)", draw_histogram(B_masked, (255,0,0)))
cv2.imshow("Green Histogram (Masked)", draw_histogram(G_masked, (0,255,0)))
cv2.imshow("Red Histogram (Masked)", draw_histogram(R_masked, (0,0,255)))

cv2.waitKey(0)
cv2.destroyAllWindows()
