# 🤖 Jarvis — Assistant IA Personnel Desktop

Assistant personnel modulaire, vocal et graphique pour Windows, conçu pour tourner 24/24 en arrière-plan avec **0 % d'impact GPU en jeu** et **zéro conflit avec les anti-cheats**.

Il repose sur une architecture d'agent autonome (**ReAct** + *Function Calling*), une interface compagnon 2D légère (**PyQt6**) et un système de validation **Human-in-the-Loop** avant toute action irréversible.

---

## ✨ Fonctionnalités clés

### Noyau & Interface
- **Avatar 2D réactif :** Fenêtre transparente sans bordure (`PyQt6`) avec gestion d'états (`idle`, `listening`, `thinking`, `talking`, `sleeping`).
- **Validation visuelle (Human-in-the-Loop) :** Pop-up flottante pour valider ou annuler un résultat avant sauvegarde (image détourée, brouillon de mail, modification de fichiers).
- **Mode *Game Guard* automatique :** Surveillance des processus (`psutil`) pour mettre l'avatar en veille et libérer les ressources dès qu'un jeu est lancé.
- **Exécution autonome & sécurisée :** Boucle d'agent capable d'écrire et d'exécuter des scripts Python à la volée dans un environnement délimité (*sandbox*).

### Modules & Intégrations
- **Voix (Optionnel / Phase 3) :** Détection de mot-clé légère sur CPU (`openWakeWord`), transcription et synthèse vocale (`edge-tts` / `kokoro`) avec *lip-sync* basique.
- **Mails & Veille :** Connexion OAuth2 à l'API Gmail pour filtrer et notifier uniquement les messages importants.
- **Dessin numérique :** Indexation de références locales et aide à la retouche rapide (`rembg`, `Pillow`).
- **Apprentissage & Carrière :** Mode tuteur code (sans solution directe), préparation d'entretiens techniques (C++ / Unreal Engine) et génération de flashcards de langues (Anki).

---

## 🏗️ Architecture du projet

```text
jarvis-desktop/
├── assets/
│   └── sprites/           # PNG transparents de même résolution (idle, talking, sleeping...)
├── core/
│   ├── agent.py           # Boucle ReAct et appels API LLM (google-genai)
│   ├── memory.py          # Gestion de la base locale SQLite (rappels, tags, logs)
│   └── watcher.py         # Surveillance des processus Windows (Game Guard)
├── tools/
│   ├── files.py           # Lecture/écriture sécurisée dans les dossiers autorisés
│   ├── executor.py        # Exécution de scripts Python en sandbox
│   ├── gmail_client.py    # Connecteur API Gmail (OAuth2)
│   └── web.py             # Recherche web et extraction de contenu
├── ui/
│   ├── avatar_window.py   # Fenêtre transparente principale (PyQt6)
│   ├── preview_popup.py   # Fenêtre de validation Human-in-the-Loop
│   └── signals.py         # Signaux/Slots Qt pour la communication inter-threads
├── voice/
│   ├── wake_word.py       # Détection de mot-clé sur CPU
│   ├── stt.py             # Reconnaissance vocale (Speech-to-Text)
│   └── tts.py             # Synthèse vocale et calcul d'amplitude (lip-sync)
├── sandbox/               # Dossier isolé pour les fichiers temporaires et scripts IA
├── .env.example           # Modèle pour les variables d'environnement / clés API
├── .gitignore
├── main.py                # Point d'entrée (ou main.pyw pour lancement silencieux)
├── requirements.txt       # Dépendances Python
└── README.md
