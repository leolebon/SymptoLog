import os
import streamlit as st
from langchain_core.tools import tool
from langchain_ollama import ChatOllama
from chatbot import *

# inits model
model = ChatOllama(
    model="llama3.2:latest",
    temperature=0,
)

# database
medic_base = "/medic_base"

#

st.header("SymptoLog")

messages = [
    ("system", prompt_chatbot(),),
    ("human", get_text() ),
    ]

reponse = model.invoke(messages)

st.text(reponse)



get_text()
get_text()
get_text()

# def get_symptome()
