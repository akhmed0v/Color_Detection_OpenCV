import cv2
from PIL import Image
import numpy as np
import util


yellow = [0,255, 255] # yellow im RGB colorspace
cap = cv2.VideoCapture(2)

while True:
    ret, frame = cap.read()
    img_hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    lowerlimit, upperlimit = util.get_limits(yellow)

    mask = cv2.inRange(img_hsv, lowerlimit, upperlimit) 
    maskk  = Image.fromarray(mask)
    bbox = maskk.getbbox()
    print(bbox)

    if bbox is not None:
        x1, y1, x2, y2 = bbox

        cv2.rectangle(frame, (x1,y1), (x2,y2), (0,255,0), 3)

    cv2.imshow('Title', frame)
    if cv2.waitKey(40) & 0xFF==ord('q'):
        break

