# Puissance 4 — Projet Python

Résumé
- Jeu Puissance 4 avec interface graphique (fenêtre visible, animations et rendu soigné).
- Conçu en modules (plusieurs fichiers) : logique du jeu, interface, gestion des assets, etc.

Fonctionnalités
- Partie locale pour 2 joueurs.
- IA basique (optionnelle).
- Interface graphique responsive (souris, animations).
- Chargement d'assets (images, sons).
- Sauvegarde/chargement de partie (optionnel).

Prérequis
- Python 3.8+
- Bibliothèques (exemple) :
    - pygame
    - (ou tkinter / pyglet selon implémentation)

Installation
1. Cloner le dépôt :
     git clone <url-du-depot>
2. Créer un environnement virtuel :
     python -m venv .venv
     source .venv/bin/activate  (Linux/macOS)  
     .venv\Scripts\activate     (Windows)
3. Installer les dépendances :
     pip install -r requirements.txt
     (ou pip install pygame)

Structure suggérée du projet
- README.md
- requirements.txt
- src/
    - main.py             # point d'entrée (lance la fenêtre)
    - game/
        - board.py          # logique du plateau et règles
        - player.py         # classes joueurs / IA
        - engine.py         # gestion du déroulé de la partie
    - ui/
        - gui.py            # affichage, événements, animations
        - assets.py         # chargement images/sons
- assets/
    - images/
    - sounds/
- docs/                 # captures d'écran, notes
- tests/                # tests unitaires

Exécution
- Depuis la racine du projet :
    python -m src.main
- Ou, si main.py est à la racine de src :
    python src/main.py

Bonnes pratiques
- Séparer logique et affichage (game/ vs ui/).
- Tester la logique du jeu sans dépendance GUI.
- Gérer la taille de la fenêtre et la mise à l’échelle des assets.

Contribution
- Ouvrir une issue pour proposer une fonctionnalité ou signaler un bug.
- Faire des branches de fonctionnalité et des pull requests claires.
- Respecter le style de code (PEP8) et ajouter des tests pour les nouvelles fonctions.

Licence
- Ajouter ici la licence choisie (MIT, Apache-2.0, etc.)

Captures et démo
- Ajouter des captures dans docs/ ou une courte vidéo GIF/MP4 dans assets/ pour présenter le rendu graphique.

Notes
- Adapter les instructions d'installation et d'exécution selon la bibliothèque graphique choisie (pygame, tkinter, ...).
- Mettre à jour requirements.txt avec les versions exactes des dépendances.
