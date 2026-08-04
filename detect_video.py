from ultralytics import YOLO
import cv2
m=YOLO('yolov8n.pt')
cap=cv2.VideoCapture('videos/sample.mp4')
while cap.isOpened():
 ret,f=cap.read()
 if not ret: break
 cv2.imshow('Video',m(f)[0].plot())
 if cv2.waitKey(1)==ord('q'): break
cap.release();cv2.destroyAllWindows()
