# Suivi de l'avancement - Projet TaskAPI

Ce fichier sert à suivre l'état d'avancement du développement de TaskAPI sur 7 jours.

## Jour 1 : Initialisation du projet
- [ ] Installer les dépendances (FastAPI, Uvicorn, SQLAlchemy, PyJWT).
- [ ] Créer le fichier `main.py` avec un endpoint `/health`.
- [ ] Initialiser le repo GitHub public.
- [ ] Créer un `README.md` initial.
- [ ] Configurer le fichier `.gitignore`.

## Jour 2 : Configuration de la base de données
- [ ] Configurer SQLAlchemy pour utiliser SQLite (`tasks.db`).
- [ ] Définir le modèle `Task` dans `models.py`.
- [ ] Créer un endpoint pour lister les tâches (même si la liste est vide).
- [ ] Mettre à jour le `README.md` avec les instructions pour la base de données.

## Jour 3 : Endpoints CRUD
- [ ] Créer les schémas Pydantic dans `schemas.py`.
- [ ] Implémenter les endpoints pour créer, lire, mettre à jour et supprimer des tâches.
- [ ] Organiser la logique CRUD dans un fichier dédié (par exemple, `crud.py`).
- [ ] Tester les endpoints avec la documentation Swagger (`/docs`).
- [ ] Mettre à jour le `README.md` avec la liste des endpoints CRUD.

## Jour 4 : Authentification JWT
- [ ] Ajouter un modèle `User` dans `models.py`.
- [ ] Créer les endpoints pour l'inscription (`/register`) et la connexion (`/login`) dans `auth.py`.
- [ ] Protéger les endpoints CRUD pour exiger un token JWT valide.
- [ ] Mettre à jour le `README.md` avec les instructions pour l'authentification.

## Jour 5 : Tests unitaires
- [ ] Installer Pytest.
- [ ] Créer le dossier `tests/`.
- [ ] Écrire des tests unitaires pour les endpoints `/health`, la création de tâches et la connexion.
- [ ] Tester les cas d'erreur (ex: tâche non trouvée).

## Jour 6 : Déploiement
- [ ] Créer un compte sur Render.
- [ ] Configurer le projet sur Render pour le déploiement.
- [ ] Ajouter les variables d'environnement nécessaires (ex: `SECRET_KEY`).
- [ ] Déployer l'API et tester l'URL publique.
- [ ] Mettre à jour le `README.md` avec le lien de l'API déployée.

## Jour 7 : Améliorations et documentation
- [ ] Ajouter un filtrage des tâches par statut (`GET /tasks?status=done`).
- [ ] Finaliser le `README.md` avec une description complète et des exemples d'utilisation.
- [ ] Inviter la communauté à contribuer.
