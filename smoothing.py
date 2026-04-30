import cv2 as cv

img = cv.imread("photos/boston.jpg")
cv.imshow("Boston", img)

# Averaging
average = cv.blur(img, (7, 7))
cv.imshow("Average Blur", average)

# Guassian Blur
gauss = cv.GaussianBlur(img, (7, 7), 0)
cv.imshow("Gaussian Blur", gauss)

# Median blur
median = cv.medianBlur(img, 7)
cv.imshow("Median Blur", median)

# Bilateral blur
bilateral = cv.bilateralFilter(img, 10, 35, 25)
cv.imshow("Bilateral Blur", bilateral)

cv.waitKey(0)