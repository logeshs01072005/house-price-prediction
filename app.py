import streamlit as st
import pickle
import numpy as np

model = pickle.load(open('house_model.pkl', 'rb'))

st.title("House Price Prediction")

sqft_living = st.number_input("Living Area (sqft)", min_value=100)
bedrooms = st.number_input("Bedrooms", min_value=1)
bathrooms = st.number_input("Bathrooms", min_value=1)

if st.button("Predict Price"):
    features = np.array([[sqft_living, bedrooms, bathrooms]])
    prediction = model.predict(features)

    st.success(f"Predicted House Price: ${prediction[0]:,.2f}")