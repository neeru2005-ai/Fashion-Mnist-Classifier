import streamlit as st
import numpy as np
import tensorflow as tf
from PIL import Image
import os

working_dir=os.path.abspath('Fashion_MNIST')
model_path='Fashion_Mnist.keras'

#load the pre trained model
model=tf.keras.models.load_model(model_path)

#define class labels for fashion mnist dataset
class_names=['T-shirt/top','Trouser','Pullover','Dress','Coat','Sandal','Shirt','Sneaker','Bag','Ankle boot']

#function to preprocess the upload image
def preprocess(image):
    img=Image.open(image)
    img=img.resize((28,28))
    img=img.convert('L') #convert to grayscale
    img_array=np.array(img)/255.0
    img_array=img_array.reshape(1,28,28,1)
    return img_array

#streamlit app
st.title("FASHION MNIST Classifier")

upload_image=st.file_uploader("Upload an image",type=['png','jpg','jpeg'])

if upload_image is not None:
    image=Image.open(upload_image)
    col1,col2=st.columns(2)
    # col1 for show upload image
    with col1:
        resize_img=image.resize((100,100))
        st.image(resize_img)
    #col2 for predict result
    with col2:
        if st.button('Classify'):
            #preprocess the upload image
            img_array=preprocess(upload_image)

            #make a prediction using the pretrained model
            result=model.predict(img_array)
            st.write(str(result))
            predicted_class=np.argmax(result)
            prediction=class_names[predicted_class]

            st.success(f"Prediction:{prediction}")
            st.write(f"confidence:{np.max(result)}")

