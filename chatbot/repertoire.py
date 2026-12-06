import json
from langchain_core.tools import tool
from pathlib import Path
from typing import Literal, Optional

# Accès
dossier = Path.cwd()                                   # SymptoLog  
rep = dossier / "medic_base" / "repertoire.json"       # SymptoLog  --> SymptoLog/medic_base/repertoire.json

@tool
def consulter_repertoire() -> dict:
    """Consulter repertoire.json qui répertorie les maladies de la database"""

    if rep:
        # Ouvrir le répertoire
        with open(rep, "r", encoding="utf-8") as f:
            data = json.load(f)
            
        return data

#data = consulter_repetoire()

# Ajouter un nouveau mot clé à une maladie du répertoire
def ajout_mot_cle(maladie : str, mot_clee : str | list[str] ):
    """Ajouter un mot clé à une maladie récurrente du repertoire.json """
    data = consulter_repertoire.invoke({})
    
    if isinstance(mot_clee, str):
        liste_mots = [m.strip() for m in mot_clee.split(",") if m.strip()]
    else:
        liste_mots = mot_clee
    
    for m in liste_mots:
        if m not in data[maladie]["mots_cles"]:
            data[maladie]["mots_cles"].append(m)
            with open(rep, "r+", encoding="utf-8") as f:
                f.seek(0)
                json.dump(data, f, ensure_ascii=False, indent=4)
    return f"Mot-clé(s) : {mot_clee} ajouté à {maladie}"
            
# Ajouter une maladie au répertoire
def ajout_maladie(maladie : str,):
    """Ajouter au repertoire.json une maladie"""
    data = consulter_repertoire.invoke({})
    if maladie not in data:
        data[maladie] = {"nom":maladie, "mots_cles":[]}
        with open(rep, "r+", encoding="utf-8") as f:
            f.seek(0)
            json.dump(data, f, ensure_ascii=False, indent=4)
    return f"Maladie {maladie} ajoutée au répertoire"

#maladie = {"mots_cles": []}
#ajout_maladie(data, maladie, "test")
#ajout_mot_cle(data,"test","test mot clés")

#%%

@tool
def gerer_repertoire(action: Literal["ajout_mot_cle", "ajout_maladie", "ajout_both" ], maladie: str, mot_clee : str | list[str]| None = None):
    """Ajouter un mot clé ou Ajouter une maladie ou les 2 en même temps :
        
        Args:
        action: Choisir "ajout_both" pour ajouter une maladie ET ses mots-clés,
          "ajout_maladie" pour la maladie seule, ou "ajout_mot_cle" pour ajouter
          des mots-clés à une maladie existante.
        maladie: Le nom de la maladie.
        mot_clee: Liste de symptômes en texte simple ["mot_clee_1","mot_clee_2"]
        
        """
    if action == "ajout_mot_cle":
        return ajout_mot_cle(maladie, mot_clee)
    if action == "ajout_maladie":
        return ajout_maladie(maladie)
    if action == "ajout_both":
        ajout_maladie(maladie)
        ajout_mot_cle(maladie, mot_clee)
        return f"Maladie {maladie} et Mot-clé(s) : {mot_clee} ajoutée au répertoire"