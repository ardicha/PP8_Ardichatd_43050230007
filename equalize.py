import cv2
import numpy as np

# Baca gambar
image = cv2.imread("spongebob.jpeg")
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Histogram Equalization
eq = cv2.equalizeHist(gray)

# Tampilkan hasil: gambar asli di kiri, hasil equalization di kanan
cv2.imshow("Histogram Equalization", np.hstack([gray, eq]))

cv2.waitKey(0)
cv2.destroyAllWindows()
