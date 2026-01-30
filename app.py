import streamlit as st
import numpy as np
import pickle

# Load model
model = pickle.load(open('rfr.pkl', 'rb'))


# web app
st.title("Wine Quality Prediction Model By Ajay")
input_text = st.text_input('Enter all Wine Features')
input_text_list = input_text.split(',')
features = np.asarray(input_text_list)
prediction =model.predict(features.reshape(1,-1))
if prediction[0] == 1:
    st.write("Good Quality Wine")
else:
    st.write("Bad Quality Wine")