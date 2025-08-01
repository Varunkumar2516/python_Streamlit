import streamlit as st
st.title("Simple Login :")
name=st.text_input("Enter your name")
Email=st.text_input("Enter Email")
password=st.text_input("Enter Password")


btn=st.button("Submit")
if btn:
    if Email=='varunkumar8289@gmail.com' and password=='1234':
        st.success("Login Successfully")
    else:
        st.error("Login Failed")
# if Email=='varunkumar8289@gmail.com' and password=='1234':
    
