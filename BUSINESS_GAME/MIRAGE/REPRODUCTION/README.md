---
document: Mirage Participant's Manual
version: '2.3'
language: fr
title: Reproduire les extractions et les contrôles
content_type: reproduction
---

# Reproduire les extractions et les contrôles

Toutes les ressources destinées à ChatGPT sont déjà dans CHATGPT_EXPORT. Cette archive locale conserve les scripts et les versions utilisées pour la traçabilité. Les gabarits de lecture, les corrections de glyphes, les contrôles chiffrés et les concordances ne valent que pour cette édition et cette empreinte du PDF. Une nouvelle édition demanderait une nouvelle inspection des pages et des tableaux.

Pour reproduire le traitement avec Python 3.12 depuis ce dossier, PowerShell accepte les commandes suivantes. Choisir des répertoires neufs. L’installation des dépendances peut nécessiter un accès Internet, tout comme le premier chargement du vocabulaire o200k_base si son cache est vide. Le PDF reste en local.

```powershell
Expand-Archive -LiteralPath .\mirage_python.zip -DestinationPath .\scripts
python -m venv .\venv
.\venv\Scripts\python.exe -m pip install -r .\scripts\requirements.txt
.\venv\Scripts\python.exe .\scripts\rebuild.py ..\SOURCE\Mirage_Manual_Original.pdf ..\..\MIRAGE_REPLAY
```

Le script vérifie l’empreinte, crée un répertoire distinct, copie les entrées, reconstitue les fichiers puis exécute les contrôles. Le sous-dossier MIRAGE contient les documents. Le répertoire .mirage_build de cette reproduction contient les données intermédiaires. Les horodatages internes des classeurs et des archives peuvent modifier leur empreinte. Les assertions portent aussi sur les valeurs, types et en-têtes.

Les inspections visuelles de l’édition de référence ont servi à établir les modèles et les corrections. Réexécuter les scripts reproduit ces choix. Pour un audit indépendant, comparer les captures aux lignes de Results et au manuel sans utiliser les corrigés comme source.
