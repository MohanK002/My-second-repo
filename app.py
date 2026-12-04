
import streamlit as st
import streamlit as st

st.title("Student Marks Calculator")

name = st.text_input("Enter your name")

    
# Add three subject inputs here
a = 50
b = 70
c = 90
# Calculate average when button is clicked
if st.button('Calculate average'):
    st.success(f'The average of the three subjects is {a+b+c/3}')