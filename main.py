import streamlit as st
import random

st.title("The Awesome Number Generator")

if st.button("Generate"):
    number = random.randint(1, 10)
    st.write("Your number is: " {number})
