import json
from langchain_core.tools import tool
from pathlib import Path

# Accès
dossier = Path.cwd().parent                            # SymptoLog/chatbot  --> SymptoLog
rep = dossier / "medic_base" / "repertoire.json"       # SymptoLog  --> SymptoLog/medic_base/repertoire.json

@tool
# Consultes le répertoire des maladies
def consulter_repetoire() -> dict:
    """Consulter repertoire.json qui répertorie les maladies de la database"""


    # Ouvrir le répertoire
    with open(rep, "r", encoding="utf-8") as f:
        data = json.load(f)
            
   
    return data

#data = consulter_repetoire()

@tool
# Ajouter un nouveau mot clé à une maladie du répertoire
def ajout_mot_cle(data : dict, maladie : str, newmot : str ):
    """Ajouter un mot clé à une maladie récurrente du repertoire.json """
    if newmot not in data[maladie]["mots_cles"]:
        data[maladie]["mots_cles"].append(newmot)
        with open(rep, "r+", encoding="utf-8") as f:
            f.seek(0)
            json.dump(data, f, ensure_ascii=False, indent=4)
            
@tool
# Ajouter une maladie au répertoire
def ajout_maladie(data : dict, maladie : dict, nom : str):
    """Ajouter au repertoire.json une maladie"""
    if nom not in data:
        data[nom] = maladie
        with open(rep, "r+", encoding="utf-8") as f:
            f.seek(0)
            json.dump(data, f, ensure_ascii=False, indent=4)

#maladie = {"mots_cles": []}
#ajout_maladie(data, maladie, "test")
#ajout_mot_cle(data,"test","test mot clés")

#%%
    
def modifier_repertoire():
    
    # Accès
    dossier = Path.cwd().parent                            # SymptoLog/chatbot  --> SymptoLog
    rep = dossier / "medic_base" / "repertoire.json"       # SymptoLog  --> SymptoLog/medic_base/repertoire.json
    
    # Supprimer le répertoire obsolète
    with open(rep, "w", encoding="utf-8") as f:
        data = json.load(f)