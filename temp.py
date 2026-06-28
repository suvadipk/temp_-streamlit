import streamlit as st

# Title
st.title("Temperature Converter")
st.subheader("Fahrenheit to Celsius")

# User input
f = st.number_input("Please enter temperature in Fahrenheit (°F):")

# Convert button
if st.button("Convert"):
    cel = (f - 32) * 5 / 9

    st.success(f"The temperature in Celsius is: {cel:.2f} °C")