import streamlit as st
import requests

st.title("Customer Churn Prediction")

age = st.number_input("Customer Age", 18, 100)
credit = st.number_input("Credit Limit")
transactions = st.number_input("Total Transactions")

if st.button("Predict"):
    data = {
        "Customer_Age": age,
        "Credit_Limit": credit,
        "Total_Trans_Ct": transactions
    }
    response = requests.post("http://127.0.0.1:8000/predict", json=data)
    st.write("Status code:", response.status_code)
    st.write("Raw response text:")
    st.write(response.text)

