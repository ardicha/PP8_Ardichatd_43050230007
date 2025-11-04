import numpy as np
import cv2

# Membuat gambar hitam kosong ukuran 300x300 piksel
rectangle = np.zeros((300, 300), dtype="uint8")
cv2.rectangle(rectangle, (25, 25), (275, 275), 255, -1)
cv2.imshow("Rectangle", rectangle)
# Membuat lingkaran putih di tengah
circle = np.zeros((300, 300), dtype="uint8")
cv2.circle(circle, (150, 150), 150, 255, -1)
cv2.imshow("Circle", circle)
# Operasi AND - hanya area yang tumpang tindih yang terlihat putih
bitwiseAnd = cv2.bitwise_and(rectangle, circle)
cv2.imshow("AND", bitwiseAnd)
cv2.waitKey(0)
# Operasi OR - gabungan semua area putih dari kedua bentuk
bitwiseOr = cv2.bitwise_or(rectangle, circle)
cv2.imshow("OR", bitwiseOr)
cv2.waitKey(0)
# Operasi XOR - hanya area yang tidak tumpang tindih yang terlihat putih
bitwiseXor = cv2.bitwise_xor(rectangle, circle)
cv2.imshow("XOR", bitwiseXor)
cv2.waitKey(0)
# Operasi NOT - membalik warna (hitam ↔ putih)
bitwiseNot = cv2.bitwise_not(circle)
cv2.imshow("NOT", bitwiseNot)
cv2.waitKey(0)

cv2.destroyAllWindows()
