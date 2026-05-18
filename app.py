import streamlit as st
import pickle
import numpy as np


st.set_page_config(
    page_title="Car Price Prediction",
    page_icon="🚗",
    layout="wide"
)


with open(
    "model.pkl",
    "rb"
) as file:

    model = pickle.load(
        file
    )


with open(
    "scaler.pkl",
    "rb"
) as file:

    scaler = pickle.load(
        file
    )


st.title(
    "🚗 Car Price Prediction"
)


col1, col2 = st.columns(2)


with col1:

    present_price = st.number_input(
        "Present Price",
        value=5.0
    )

    kms = st.number_input(
        "Kms Driven",
        value=50000
    )

    owner = st.number_input(
        "Owners",
        value=0
    )


with col2:

    age = st.number_input(
        "Car Age",
        value=5
    )

    fuel = st.selectbox(
        "Fuel Type",
        ["Petrol", "Diesel", "CNG"]
    )

    transmission = st.selectbox(
        "Transmission",
        ["Manual", "Automatic"]
    )


fuel_map = {
    "CNG":0,
    "Diesel":1,
    "Petrol":2
}

trans_map = {
    "Automatic":0,
    "Manual":1
}


if st.button(
    "Predict"
):

    input_data = np.array([[
        present_price,
        kms,
        fuel_map[fuel],
        0,
        trans_map[transmission],
        owner,
        age
    ]])


    input_data = scaler.transform(
        input_data
    )


    prediction = model.predict(
        input_data
    )


    st.success(
        f"Predicted Price: ₹ {prediction[0]:.2f} Lakhs"
    )