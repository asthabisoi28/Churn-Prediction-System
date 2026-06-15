import streamlit as st
import requests

# Page Config
st.set_page_config(
    page_title="Customer Churn Prediction",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
.main {
    padding-top: 1rem;
}

.stButton > button {
    width: 100%;
    border-radius: 10px;
    height: 50px;
    font-size: 18px;
}

.metric-card {
    background-color: #f0f2f6;
    padding: 15px;
    border-radius: 10px;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)

# Header
st.title("📊 Customer Churn Prediction Dashboard")
st.markdown(
    "Predict whether a customer is likely to churn based on customer attributes."
)

# Sidebar
with st.sidebar:
    st.header("📝 Customer Details")

    age = st.slider(
        "Customer Age",
        min_value=18,
        max_value=100,
        value=35
    )

    credit = st.number_input(
        "Credit Limit",
        min_value=0.0,
        value=5000.0
    )

    transactions = st.number_input(
        "Total Transactions",
        min_value=0,
        value=50
    )

# Main Layout
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Age", age)

with col2:
    st.metric("Credit Limit", f"{credit:,.0f}")

with col3:
    st.metric("Transactions", transactions)

st.divider()

if st.button("🔍 Predict Churn"):

    data = {
        "Customer_Age": age,
        "Credit_Limit": credit,
        "Total_Trans_Ct": transactions
    }

    try:
        response = requests.post(
            "http://127.0.0.1:8000/predict",
            json=data
        )

        if response.status_code == 200:

            result = response.json()

            st.success("Prediction Completed Successfully")

            st.subheader("📈 Prediction Result")

            st.json(result)

            # If backend returns prediction
            if isinstance(result, dict):

                prediction = (
                    result.get("prediction")
                    or result.get("Prediction")
                )

                if prediction is not None:

                    if str(prediction).lower() in [
                        "1",
                        "true",
                        "churn",
                        "yes"
                    ]:
                        st.error("🔴 High Churn Risk")
                        st.markdown("""
                        ### Recommended Actions
                        - Offer loyalty benefits
                        - Contact customer proactively
                        - Provide personalized offers
                        """)
                    else:
                        st.success("🟢 Low Churn Risk")
                        st.markdown("""
                        ### Customer Status
                        Customer is likely to stay.
                        Continue regular engagement.
                        """)

        else:
            st.error(f"API Error: {response.status_code}")
            st.write(response.text)

    except requests.exceptions.ConnectionError:
        st.error(
            "❌ Backend server is not running.\n\n"
            "Start FastAPI first:\n"
            "uvicorn main:app --reload"
        )

    except Exception as e:
        st.error(f"Unexpected Error: {e}")

st.divider()

st.subheader("📌 Business Insight")

st.info(
    "Customers with lower transaction activity and "
    "lower credit utilization often show a higher probability "
    "of churn. Monitoring these metrics helps improve retention."
)