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

# database et tools
medic_base = "/medic_base"
tools = [trouver_top_maladie]
tools_map = {t.name: t for t in tools}


# inits model
llm_tools = ChatOllama(
    model="llama3.2:latest",
    temperature=1,
).bind_tools(tools)

#chain = llm_tools






# if user_input:
#     tool_call_results = llm_tools.invoke(messages)
    
#     for call in tool_call_results.tool_calls:
#         tool_name = call["name"]
#         tool_args = call["args"]
            
#         if tool_name in tools_map:
#             # Exécution de la fonction
#             resultat_execution = tools_map[tool_name].invoke(tool_args)
#             st.success(f"Action effectuée : {resultat_execution}")

user_input = get_text()

if user_input:
    # --- L'utilisateur entre un message ---
    messages = [
        ("system", prompt_chatbot()),
        ("human", user_input ),
    ]   

    # --- Premier appel au LLM ---
    ai_msg = llm_tools.invoke(messages)
    messages.append(ai_msg)  # historique de la demande d'outil
    st.write("Appels d'outils détectés :", ai_msg.tool_calls)   #debog
    
    # --- Utilisation d'un ou plusieurs outils ---
    if ai_msg.tool_calls:
        for call in ai_msg.tool_calls:
            tool_name = call["name"]
            tool_args = call["args"]

            if tool_name in tools_map:
                # Exécution de votre fonction Python
                resultat_execution = tools_map[tool_name].invoke(tool_args)
                st.toast(f"Outil utilisé : {tool_name}")  # Notification discrète

                # On renvoie le résultat au LLM en liant l'ID de l'appel
                messages.append(
                    ToolMessage(
                        content=str(resultat_execution),
                        tool_call_id=call["id"]
                    )
                )

        # 4. Deuxième appel au LLM pour qu'il formule sa réponse finale avec les données de l'outil
        reponse_finale = llm_tools.invoke(messages)
        st.write(reponse_finale.content)

    # 5. Si le LLM répond directement sans outil
    else:
        st.write(ai_msg.content)

# reponse = model.invoke(messages)

#    st.write(tool_call_results.tool_calls)



