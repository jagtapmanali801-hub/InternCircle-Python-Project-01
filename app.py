
import streamlit as st

st.set_page_config(
    page_title="Interactive Calculator",
    page_icon="🧮",
    layout="centered"
)

st.title("🧮 Interactive Calculator")
st.write("Calculator & Unit Converter")
st.divider()

option = st.selectbox(
    "Choose an operation",
    [
        "Addition",
        "Subtraction",
        "Multiplication",
        "Division",
        "KM to Miles",
        "Celsius to Fahrenheit",
        "KG to Pounds"
    ]
)

if option in ["Addition", "Subtraction", "Multiplication", "Division"]:
    num1 = st.number_input("Enter first number", value=0.0)
    num2 = st.number_input("Enter second number", value=0.0)

    if st.button("Calculate"):
        if option == "Addition":
            result = num1 + num2
        elif option == "Subtraction":
            result = num1 - num2
        elif option == "Multiplication":
            result = num1 * num2
        elif option == "Division":
            if num2 == 0:
                st.error("Cannot divide by zero!")
                result = None
            else:
                result = num1 / num2

        if result is not None:
            st.success(f"Result: {result}")

else:
    value = st.number_input("Enter value", value=0.0)

    if st.button("Convert"):
        if option == "KM to Miles":
            result = value * 0.621371
            unit = "Miles"
        elif option == "Celsius to Fahrenheit":
            result = (value * 9/5) + 32
            unit = "°F"
        else:
            result = value * 2.20462
            unit = "Pounds"

        st.success(f"Converted Value: {result:.2f} {unit}")

st.divider()
st.caption("Developed as part of InternCircle Python Project 01")
