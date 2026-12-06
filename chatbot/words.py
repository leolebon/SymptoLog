import ollama
from langchain_ollama import OllamaEmbeddings
import numpy as np
from chatbot.repertoire import *
import matplotlib.pyplot as plt
import time

# Initialisation du modèle


embeddings_model = OllamaEmbeddings(model="embeddinggemma")




def similarite_cosinus(vec1, vec2):
    return np.dot(vec1, vec2) / (np.linalg.norm(vec1) * np.linalg.norm(vec2))

# def trouver_meilleure_maladie(phrase_usr: str, seuil: float = 0.4):
#     vec_usr = embeddings_model.embed_query(phrase_usr)
    
#     meilleur_id = None
#     meilleur_score = -1.0
    
#     for maladie_id, vec_maladie in vec_rep.items():
#         score = similarite_cosinus(vec_usr, vec_maladie)
#         if score > meilleur_score:
#             meilleur_score = score
#             meilleur_id = maladie_id
            
#     if meilleur_score >= seuil:
#         return meilleur_id, round(float(meilleur_score), 3)
#     return None, 0.0

@tool
def trouver_top_maladie(phrase_usr: str, seuil: float = 0.4):
    """Trouver les maladies qui correspondent le plus au message de l'utilisateur"""
    # --- Récupérer le répertoire / Faire l'embedding sur chaque maladie : mots_clee ---
    rep = consulter_repertoire.invoke({})
    maladies = list(rep.keys())                                 # liste des noms de maladies
    textes = [
        f"{rep[m]['nom']} : {', '.join(rep[m]['mots_cles'])}" for m in maladies
    ]

    vecteurs = embeddings_model.embed_documents(textes)         # embedding qui prend une liste de str
    vec_rep = dict(zip(maladies, vecteurs))                     # associe chaque maladie à son vecteur d'embedding
    
    # --- Faire l'embedding sur le message de l'utilisateur / 
    # Calculer le cosinus entre chaque maladie et ses mots clées avec le msg usr ---
    vec_usr = embeddings_model.embed_query(phrase_usr)
    scorelist = {}
    for maladie, vec_maladie in vec_rep.items():
        score = similarite_cosinus(vec_usr, vec_maladie)
        if score > seuil:
            scorelist[maladie] = round(score,3)
    return scorelist                                            # dictionnaire pas une liste

# debut = time.perf_counter()
# print(trouver_meilleure_maladie("j'ai mal au dos et aux jambes et quand je fais pipi"))
# fin = time.perf_counter()
# duree_ms = (fin - debut) * 1000
# print(duree_ms)

# debut = time.perf_counter()
# print(trouver_top_maladie("j'ai mal au dos et aux jambes et quand je fais pipi"))
# fin = time.perf_counter()
# duree_ms = (fin - debut) * 1000
# print(duree_ms)


