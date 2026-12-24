# Oracle Ye

Application de bureau Python qui affiche une citation de Kanye West traduite en français.

## Fonctionnalités

- Citation aléatoire via l'API [kanye.rest](https://api.kanye.rest)
- Traduction en français avec MyMemory, et Google Traduction en secours
- Cache des traductions pendant l'exécution
- Citation affichée en anglais si la traduction échoue

## Prérequis

- Python 3 avec Tkinter
- Une connexion Internet

## Installation

```bash
pip install requests deep-translator
```

## Lancement

Depuis le dossier du projet :

```bash
python main.py
```

Clique sur le bouton pour obtenir une nouvelle citation.

## Structure

```
.
├── main.py          # application
├── background.png   # fond du canvas
├── kanye.png        # image du bouton
└── README.md
```

## Limites

Les services de traduction gratuits ont des quotas : ils peuvent refuser temporairement une requête.
