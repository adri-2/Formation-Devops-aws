"""
Exercice 1 - EXEMPLE COMPLET

Ce test montre les bases de pytest avec Django REST Framework :
1. marquer le test avec django_db ;
2. utiliser les objets Author et le client HTTP ;
3. envoyer une requete POST ;
4. verifier la reponse HTTP ;
5. verifier les donnees retournees ;
6. verifier que la modification existe bien en base.

Pour lancer uniquement ce test :
    python -m pytest app/test_01_create_author_solved.py -v
"""

import pytest
from rest_framework import status

from app.models import Author


@pytest.mark.django_db
def test_create_author(client):
    # 1. Les donnees envoyees au format JSON.
    data = {
        "name": "Octavia Butler",
        "biography": "Autrice americaine de science-fiction.",
    }

    # 2. client est fourni par pytest-django.
    #    Le premier argument est l'URL et le second est le contenu JSON.
    response = client.post("/api/authors/", data, content_type="application/json")

    # 3. assert doit etre vrai pour que le test reussisse.
    #    201 signifie "ressource creee avec succes".
    assert response.status_code == status.HTTP_201_CREATED

    # 4. response.json() transforme la reponse JSON en dictionnaire Python.
    body = response.json()
    assert body["name"] == "Octavia Butler"
    assert body["biography"] == "Autrice americaine de science-fiction."
    assert "id" in body

    # 5. On verifie aussi le comportement reel en base de donnees.
    author = Author.objects.get(pk=body["id"])
    assert author.name == "Octavia Butler"
    assert Author.objects.count() == 1

