import os
import streamlit as st
from langchain_ollama import ChatOllama
from chatbot.prompt import *
from chatbot.functions import *
from chatbot.repertoire import *

# database et tools
medic_base = "/medic_base"
tools = [consulter_repetoire, ajout_mot_cle, ajout_maladie]

# inits model
model = ChatOllama(
    model="llama3.2:latest",
    temperature=0,
).bind_tools(tools)

st.header("SymptoLog")

messages = [
    ("system", prompt_chatbot(),),
    ("human", get_text() ),
    ]

reponse = model.invoke(messages)

st.write(reponse.content)


# def get_symptome()
