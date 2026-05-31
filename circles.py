import cv2
import numpy as np

ghost=cv2.imread('images/ghost.png')

grayghost=cv2.imread('images/ghost.png',0)
filter=cv2.bilateralFilter(grayghost,10,100,100)
cv2.imshow('blur',filter)
cv2.waitKey(0)
circles=cv2.HoughCircles(filter,cv2.HOUGH_GRADIENT,1,50,param1=50,param2=25,minRadius=10,maxRadius=100)
print(circles[0])

detectedcircles=np.uint16(np.around(circles))
print(detectedcircles)