import streamlit as st

st.title("Hello World")

st.write("Machine Learning")

st.write("Deep Learning")

#text=st.text_input("Enter the text")
#a=st.number_input("Enter the number")

st.image(r"C:\Users\Harshitha Kalyanam\Downloads\Mountain.jpg")

import cv2
img=cv2.imread(r"C:\Users\Harshitha Kalyanam\Downloads\Mountain.jpg")

st.image(img)
st.write("Resize it")
Height=st.slider("select the Height",100,500)
Width=st.slider("select the Width",100,500)

img1=cv2.resize(img,(Width,Height))
st.image(img1)

