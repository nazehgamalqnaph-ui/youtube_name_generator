import streamlit as st

st.title("YouTube Channel name Generator")

name = st.text_input("What is your name?")
channel = st.text_input("What is your channel?")

if st.button("Generate Name"):



    st.success(f"You could name your channel({name} with {channel})")