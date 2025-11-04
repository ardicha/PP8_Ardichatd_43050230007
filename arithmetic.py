from __future__ import print_function
import numpy as np
import cv2

# Membaca gambar langsung dari file
image = cv2.imread("spongebob.jpeg")
cv2.imshow("Original", image)

# Operasi numerik pada nilai pixel
print("max of 255: {}".format(cv2.add(np.uint8([200]), np.uint8([100]))))
print("min of 0: {}".format(cv2.subtract(np.uint8([50]), np.uint8([100]))))
print("wrap around (numpy +): {}".format(np.uint8([200]) + np.uint8([100])))
print("wrap around (numpy -): {}".format(np.uint8([50]) - np.uint8([100])))

# Tambah kecerahan (brightness)
M = np.ones(image.shape, dtype="uint8") * 100
added = cv2.add(image, M)
cv2.imshow("Added (Brightness +100)", added)

# Kurangi kecerahan
M = np.ones(image.shape, dtype="uint8") * 50
subtracted = cv2.subtract(image, M)
cv2.imshow("Subtracted (Brightness -50)", subtracted)

cv2.waitKey(0)
cv2.destroyAllWindows()
