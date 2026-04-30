import cv2 as cv

img = cv.imread('photos/profile.jpg')

cv.imshow('Profile', img)



cv.waitKey(0)