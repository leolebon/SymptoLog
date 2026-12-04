import streamlit as st
from langchain_core.tools import tool
from langchain_ollama import ChatOllama

def get_text():
    input_text = st.text_input("You: ", "Hello, how are you?", key="input")
    return input_text
