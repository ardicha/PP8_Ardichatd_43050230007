import cv2

image = cv2.imread("spongebob.jpeg")
cv2.imshow("Original", image)

# Crop bagian tengah atau area yang aman
cropped = image[30:120, 40:160]  # y: 30–120, x: 40–160
cv2.imshow("Cropped Spongebob", cropped)

cv2.waitKey(0)
cv2.destroyAllWindows()
