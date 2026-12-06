import streamlit as st
from langchain_core.tools import tool
from langchain_ollama import ChatOllama

def get_text():
    return st.text_input(
        "Votre message",
        placeholder="Décrivez vos symptômes ou ajoutez une maladie...",
        label_visibility="collapsed",
        key="input"
    )