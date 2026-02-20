from dotenv import load_dotenv
load_dotenv()
import streamlit as st
import os
import google.generativeai as genai


genai.configure(api_key = os.getenv("GOOGLE_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

def my_output(query):
    response = model.generate_content(query)
    return response.text

## For UI
st.set_page_config(page_title="Query_Bot")
st.header("Qyery_Bot")
input = st.text_input("Input",key = "input")
submit = st.button("Ask Your Query ")

if submit:
    response = my_output(input)
    st.subheader("The Response is :")
    st.write(response)