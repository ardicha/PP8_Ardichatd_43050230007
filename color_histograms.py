import cv2
import numpy as np

# Baca gambar
image = cv2.imread("spongebob.jpeg")
cv2.imshow("Original", image)

# Pisahkan channel warna
B, G, R = cv2.split(image)

# Fungsi untuk membuat histogram 1D sebagai gambar
def draw_histogram(channel, color_name, color_bgr):
    hist = cv2.calcHist([channel], [0], None, [256], [0, 256])
    hist = cv2.normalize(hist, hist, 0, 300, cv2.NORM_MINMAX)
    hist_image = np.zeros((300, 256, 3), dtype=np.uint8)
    for x, y in enumerate(hist):
        cv2.line(hist_image, (x, 300), (x, 300 - int(y)), color_bgr)
    cv2.imshow(f"{color_name} Histogram", hist_image)

# Tampilkan histogram 1D untuk tiap channel
draw_histogram(B, "Blue", (255, 0, 0))
draw_histogram(G, "Green", (0, 255, 0))
draw_histogram(R, "Red", (0, 0, 255))

# Histogram 2D sederhana (contoh: G-B)
hist2d = cv2.calcHist([G, B], [0, 1], None, [32, 32], [0, 256, 0, 256])
hist2d = cv2.normalize(hist2d, hist2d, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)
hist2d_color = cv2.applyColorMap(hist2d, cv2.COLORMAP_JET)
cv2.imshow("2D Histogram G-B", cv2.resize(hist2d_color, (300, 300), interpolation=cv2.INTER_NEAREST))

cv2.waitKey(0)
cv2.destroyAllWindows()
