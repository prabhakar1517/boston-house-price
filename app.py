import streamlit as st
import pandas as pd
import joblib


encoders = joblib.load("encoders.pkl")

st.title("🏠 Boston House Price Prediction App")
st.write("Predict house prices in Boston based on various features.")

# Input fields
st.subheader("Enter House Details")

col1, col2 = st.columns(2)

with col1:
    crim = st.number_input("CRIM - Crime Rate", min_value=0.0, max_value=100.0, value=0.5, 
                           help="Per capita crime rate by town")
    zn = st.number_input("ZN - Residential Land Zoned (%)", min_value=0.0, max_value=100.0, value=0.0,
                         help="Proportion of residential land zoned for lots over 25,000 sq.ft.")
    indus = st.number_input("INDUS - Non-retail Business Acres (%)", min_value=0.0, max_value=30.0, value=10.0,
                            help="Proportion of non-retail business acres per town")
    chas = st.selectbox("CHAS - Charles River", [0, 1], 
                        help="1 if tract bounds river; 0 otherwise")
    nox = st.number_input("NOX - Nitric Oxide Concentration", min_value=0.0, max_value=1.0, value=0.5,
                          help="Nitric oxides concentration (parts per 10 million)")
    rm = st.number_input("RM - Average Rooms", min_value=3.0, max_value=10.0, value=6.0,
                         help="Average number of rooms per dwelling")

with col2:
    age = st.number_input("AGE - Older Units (%)", min_value=0.0, max_value=100.0, value=50.0,
                          help="Proportion of owner-occupied units built prior to 1940")
    dis = st.number_input("DIS - Distance to Employment Centers", min_value=1.0, max_value=15.0, value=5.0,
                          help="Weighted distances to five Boston employment centres")
    rad = st.number_input("RAD - Highway Accessibility Index", min_value=1, max_value=24, value=5,
                          help="Index of accessibility to radial highways")
    tax = st.number_input("TAX - Property Tax Rate", min_value=100, max_value=800, value=300,
                          help="Full-value property-tax rate per $10,000")
    ptratio = st.number_input("PTRATIO - Pupil-Teacher Ratio", min_value=10.0, max_value=25.0, value=18.0,
                              help="Pupil-teacher ratio by town")
    lstat = st.number_input("LSTAT - Lower Status Population (%)", min_value=0.0, max_value=40.0, value=10.0,
                            help="% lower status of the population")

if st.button("🔮 Predict House Price", use_container_width=True):
    # Create input DataFrame
    input_data = pd.DataFrame({
        "CRIM": [crim],
        "ZN": [zn],
        "INDUS": [indus],
        "CHAS": [chas],
        "NOX": [nox],
        "RM": [rm],
        "AGE": [age],
        "DIS": [dis],
        "RAD": [rad],
        "TAX": [tax],
        "PTRATIO": [ptratio],
        "LSTAT": [lstat]
    })

    # Apply encoders if needed
    for col in input_data.columns:
        if col in encoders:
            input_data[col] = encoders[col].transform(input_data[col])

    # Make prediction
    prediction = model.predict(input_data)[0]
    
    st.success(f"### Predicted House Price: ${prediction*1000:,.2f}")
    st.info("💡 Note: Price is in thousands of dollars (median value)")
    
    # Additional insights
    st.subheader("📊 Input Summary")
    st.dataframe(input_data.T, use_container_width=True)