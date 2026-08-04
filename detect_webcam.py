from ultralytics import YOLO
import cv2
m=YOLO("yolov8n.pt")
cap=cv2.VideoCapture(0)
while True:
 ret,frm=cap.read()
 if not ret: break
 res=m(frm)
 cv2.imshow("Detection",res[0].plot())
 if cv2.waitKey(1)&0xFF==ord("q"): break
cap.release();cv2.destroyAllWindows()
