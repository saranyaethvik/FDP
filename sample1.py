import streamlit as st
st.write("Hello")
st.text_input("Enter your name")
st.number_input("Enter your age")
st.button("Submit")
st.radio("Select your gender", ["Male", "Female", "Other"])
st.checkbox("I agree to the terms and conditions")
st.selectbox("Select your country", ["USA", "Canada", "UK", "Australia"])