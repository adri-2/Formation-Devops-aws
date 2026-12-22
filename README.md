# Formation-Devops-aws

## Apprendre pytest avec ce projet Django

Le projet contient une API permettant de creer des auteurs et des livres.

### Premier test complet

Commencez par lire et lancer :

```powershell
python -m pytest app/test_01_create_author_solved.py -v
```

### Exercices

Completez les fichiers suivants, un exercice a la fois :

1. [app/test_02_list_authors_exercise.py](app/test_02_list_authors_exercise.py)
2. [app/test_03_create_book_exercise.py](app/test_03_create_book_exercise.py)
3. [app/test_04_invalid_author_exercise.py](app/test_04_invalid_author_exercise.py)
4. [app/test_05_update_delete_exercise.py](app/test_05_update_delete_exercise.py)

Chaque fichier contient les objectifs, les indices et la commande pour lancer le test.

### Commandes utiles

```powershell
# Installer les dependances
python -m pip install -r requirements.txt

# Executer tous les tests
python -m pytest -v

# Executer un seul fichier
python -m pytest app/test_02_list_authors_exercise.py -v

# Arrêter au premier test en echec
python -m pytest -x
```