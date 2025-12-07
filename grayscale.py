import streamlit as st
from PIL import Image


uploaded_image = st.file_uploader("upload Image")

with st.expander("Start Camera"):
    #start the camera
    camera_image = st.camera_input("Camera")


if camera_image:
    #create a pillow instance
    img = Image.open(camera_image)

    #convert the pillow instance to grayscale
    gray_img = img.convert("L")

    #Render the grayscale image on the webpage
    st.image(gray_img)


if uploaded_image:
    upl = Image.open(uploaded_image)

    gray_img2 = upl.convert("L")

    st.image(gray_img2)