# Agentic Data Science TP

## Propriétaires
- **Maram Jlassi**
- ## Description

Ce projet est un TP Agentic AI pour l’analyse de données et la modélisation prédictive.  
Le système utilise plusieurs agents pour :

1. Planifier le projet et définir un plan d’analyse.
2. Réaliser une **exploration de données (EDA)** précise et basée sur des outils.
3. Proposer des modèles prédictifs pour les datasets (`Titanic` et `Iris`).
4. Générer un rapport technique complet en Markdown.

Le projet utilise **Ollama LLaMA 3.1:8B** comme moteur LLM pour les agents.

---

## Structure du projet
agentic_ds_tp/
│
├─ agents/ # Agents Python (planner, data analyst, modeller, report writer)\n 
├─ tools/ # Outils pour l'EDA (CSVReaderTool, DataStatsTool)
├─ data/ # Datasets CSV (Titanic, Iris)
├─ report_final.md # Rapport généré pour Titanic
├─ report_final_iris.md # Rapport généré pour Iris
├─ main.py # Script principal pour lancer le Crew
├─ requirements.txt # Dépendances Python
├─ .gitignore # Ignorer venv, fichiers temporaires, etc.
└─ README.md
##

### Cloner le dépôt

```` ```bash ```` 
git clone git@github.com:jlassim/Agentic_DS_TP.git
cd Agentic_DS_TP
```` ``` ```` 
## Créer et activer un environnement virtuel
```` ```bash ```` 
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```` ``` ```` 
