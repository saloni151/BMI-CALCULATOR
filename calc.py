
import streamlit as st
st.markdown("<h1 style=' color: #4caf50'>Welcome to BMI Calculator! 🚀</h1>", unsafe_allow_html=True)
weight = st.number_input("Enter your weight (in kgs) ⚖")

status=st.radio("Select your height format:",("cms","m","feet"))

if(status=="cms"):
    height = st.number_input("Centimeters")
    try:
        bmi = weight / ((height/100) ** 2)
    except:
        st.text("Enter correctly")
elif(status=="m"):
    height = st.number_input("Meters")
    try:
        bmi = weight / (height ** 2)
    except:
        st.text("Enter correctly")
else:
    height = st.number_input("Feet")
    try:
        bmi = weight / ((height*0.3048) ** 2)
    except:
        st.text("Enter correctly")

if st.button("Calculate BMI"):
    st.text("Your BMI is: {}".format(bmi))
    if bmi < 16:
        st.error("You are extremely underweight")
    elif bmi >= 16 and bmi < 18.5 :
        st.warning("You are underweight")
    elif bmi >= 18.5  and bmi < 25:
        st.success(" Healthy")
    elif bmi >= 25 and bmi < 30:
        st.warning("overweight")
    elif bmi >= 30:
        st.error("Extremely overweight")