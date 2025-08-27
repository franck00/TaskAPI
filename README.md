# TaskAPI

Une API REST open source pour gérer des tâches, développée avec FastAPI.

## Installation

1. Clonez le dépôt.
2. Créez un environnement virtuel : `python3 -m venv venv`
3. Activez-le : `source venv/bin/activate`
4. Installez les dépendances : `pip install -r requirements.txt`

## Lancement

Exécutez l'application avec Uvicorn :

```bash
uvicorn app.main:app --reload
```

L'API sera disponible à l'adresse `http://127.0.0.1:8000`.

## Endpoints

### Health Check

- **GET /health** : Vérifie l'état de l'API.
