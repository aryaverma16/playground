import streamlit as st
import numpy as np
st.title("Playground")
user_input = st.text_input("enter numbers separated by commas")
if user_input:
    numbers = np.array(user_input.split(","), dtype= float)
    st.write(numbers)
st.subheader("statistical results")
mean = np.mean(numbers)
st.write("mean:", mean)
median = np.median(numbers)
st.write("Median:", median)
maximum = np.max(numbers)
minimum = np.min(numbers)
st.write("Maximum:", maximum)
st.write("Minimum:", minimum)

