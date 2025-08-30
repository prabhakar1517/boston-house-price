import streamlit as st
import numpy as np
from joblib import load

# Load trained model
model = load("Dragon.joblib")

st.title("🏠 Boston Housing Price Prediction")
st.write("This app predicts house prices using the RandomForest model trained on the Boston dataset.")

st.header("Enter House Features:")

crim = st.number_input("CRIM (per capita crime rate)", value=0.1)
zn = st.number_input("ZN (residential land zoned %)", value=0.0)
indus = st.number_input("INDUS (proportion of non-retail business acres)", value=5.0)
chas = st.selectbox("CHAS (Charles River dummy)", [0,1])
nox = st.number_input("NOX (nitric oxides concentration)", value=0.5)
rm = st.number_input("RM (avg rooms per dwelling)", value=6.0)
age = st.number_input("AGE (proportion of owner-occupied units built before 1940)", value=65.0)
dis = st.number_input("DIS (weighted distance to employment centers)", value=4.0)
rad = st.number_input("RAD (index of accessibility to highways)", value=1)
tax = st.number_input("TAX (property tax rate)", value=300)
ptratio = st.number_input("PTRATIO (pupil-teacher ratio)", value=18.0)
b = st.number_input("B (1000(Bk - 0.63)^2 where Bk is % of blacks)", value=390.0)
lstat = st.number_input("LSTAT (% lower status of population)", value=12.0)

features = np.array([[crim, zn, indus, chas, nox, rm, age, dis, rad, tax, ptratio, b, lstat]])

if st.button("Predict Price"):
    prediction = model.predict(features)
    st.success(f"🏡 Predicted House Price: ${prediction[0]:.2f}k")
