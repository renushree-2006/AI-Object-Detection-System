import streamlit as st
from ultralytics import YOLO
from PIL import Image
import numpy as np
model=YOLO("yolov8n.pt")
st.title("AI Object Detection")
f=st.file_uploader("Upload",type=["jpg","jpeg","png"])
if f:
    img=np.array(Image.open(f))
    r=model(img)
    st.image(r[0].plot(),channels="BGR")
