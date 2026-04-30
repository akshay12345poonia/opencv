import cv2 as cv
import matplotlib.pyplot as plt

img = cv.imread('photos/boston.jpg')
cv.imshow("Boston", img)

plt.imshow(img)
plt.show()

#cv.waitKey(0)