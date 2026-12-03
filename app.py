
import os
import streamlit as st
from langchain_core.tools import tool
from langchain_ollama import ChatOllama

model = ChatOllama(
    model="llama3.2:latest",
    temperature=0,
)

st.header("SymptoLog")


messages = [
    ("system", "tu es un médecin généraliste. L'utilisateur est un patient qui va te parler de ses symptomes, tu dois lui poser des questions afin d'émettre un diagnostique"),
    ("human", "je tousse depuis une semaine"),
]
    
reponse = model.invoke(messages)

st.text(reponse)
    
def get_text():
    input_text = st.text_input("You: ","Hello, how are you?", key="input")
    return input_text 

get_text()

# def get_symptome()
