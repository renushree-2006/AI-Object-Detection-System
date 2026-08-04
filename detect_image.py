from ultralytics import YOLO
import cv2
m=YOLO('yolov8n.pt')
img=cv2.imread('images/sample.jpg')
r=m(img)
cv2.imwrite('outputs/result.jpg',r[0].plot())
