import os
import streamlit as st
from langchain_ollama import ChatOllama
# from langchain_core.output_parsers.openai_tools import JsonOutputToolsParser
from langchain_core.messages import SystemMessage, HumanMessage, ToolMessage
from chatbot.prompt import *
from chatbot.functions import *
from chatbot.repertoire import *
from chatbot.words import trouver_top_maladie

st.header("SymptoLog")

# tools
tools = [trouver_top_maladie]
tools_map = {t.name: t for t in tools}


# inits model
llm_tools = ChatOllama(
    model="llama3.2:latest",
    temperature=0,
).bind_tools(tools)

#chain = llm_tools

# historique
if "messages" not in st.session_state:
    st.session_state.messages = [SystemMessage(content=prompt_chatbot())]

# Affichage des messages de la conversation en cours
for msg in st.session_state.messages:
  if msg.type in ("human", "ai") and msg.content:
    st.chat_message(msg.type).markdown(msg.content)

# if user_input:
#     tool_call_results = llm_tools.invoke(messages)
    
#     for call in tool_call_results.tool_calls:
#         tool_name = call["name"]
#         tool_args = call["args"]
            
#         if tool_name in tools_map:
#             # Exécution de la fonction
#             resultat_execution = tools_map[tool_name].invoke(tool_args)
#             st.success(f"Action effectuée : {resultat_execution}")

if user_input:= st.chat_input("Décrivez vos symptômes ou ajoutez une maladie..."):
    # --- L'utilisateur entre un message ---
    st.session_state.messages.append(HumanMessage(content=user_input))
    st.chat_message("human").markdown(user_input)
    
    with st.chat_message("assistant"):
      with st.spinner("Analyse en cours..."):   # Animation de chargement
          # --- Premier appel au LLM ---
          ai_msg = llm_tools.invoke(st.session_state.messages)
          st.session_state.messages.append(ai_msg)
    
    # --- Utilisation d'un ou plusieurs outils ---
    if ai_msg.tool_calls:
        # Ajout et affichage du message utilisateur
        for call in ai_msg.tool_calls:
            tool_name = call["name"]
            tool_args = call["args"]

            if tool_name in tools_map:
                # Exécution de votre fonction Python
                resultat_execution = tools_map[tool_name].invoke(tool_args)
                st.toast(f"Outil utilisé : {tool_name}")  # Notification discrète

                # On renvoie le résultat au LLM en liant l'ID de l'appel
                st.session_state.messages.append(
                    ToolMessage(content=str(resultat_execution), tool_call_id=call["id"])
                )

        #  Deuxième appel au LLM pour qu'il formule sa réponse finale avec les données de l'outil
        reponse_finale = llm_tools.invoke(st.session_state.messages)
        st.session_state.messages.append(reponse_finale)
        texte_reponse = reponse_finale.content

    # 5. Si le LLM répond directement sans outil
    else:
        texte_reponse = ai_msg.content
    
   # Affichage de la réponse finale de l'assistant
    with st.chat_message("assistant"):
        st.markdown(texte_reponse)
    # afficher les messages
    # for message in st.session_state.messages:
    #     with st.chat_message(message["role"]):
    #         st.markdown(message["content"])
# reponse = model.invoke(messages)

#    st.write(tool_call_results.tool_calls)



