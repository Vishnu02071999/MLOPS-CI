import streamlit as st

#streamlit Ui
st.title("Power Calculator")
st.write("Enter a number to calculate its square and cube and fifth power")

n=st.number_input("Enter a number", value=1,step=1)
square=n**2
cube=n**3
fifth=n**5

st.write(f"The square of {n} is {square}")
st.write(f"The cube of {n} is {cube}")      
st.write(f"The fifth power of {n} is {fifth}")
