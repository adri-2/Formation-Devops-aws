"""
Exercice 2 - LISTER PLUSIEURS AUTEURS

A faire :
1. Marquer la fonction avec @pytest.mark.django_db.
2. Creer deux auteurs directement avec Author.objects.create(...).
3. Envoyer une requete GET vers /api/authors/.
4. Verifier que le statut est 200.
5. Transformer la reponse avec response.json().
6. Verifier que la reponse contient deux auteurs.
7. Verifier que les noms attendus sont presents.

Conseils :
- request GET : client.get("/api/authors/")
- compter les lignes : Author.objects.count()
- lire une liste JSON : body est une liste de dictionnaires
- exemple de verification d'un nom : any(author["name"] == "..." for author in body)

Lancer votre test :
    python -m pytest app/test_02_list_authors_exercise.py -v
"""

from typing import Any

import pytest
from rest_framework import status
from app.models import Author


@pytest.mark.django_db
def test_list_authors(client: Any):
    Author.objects.create(name="Victor Hugor", biography="bon")
    Author.objects.create(name="Camur De", biography="bon")

    response = client.get("/api/authors/")
    assert response.status_code == status.HTTP_200_OK
    body = response.json()

    assert len(body) == 2
    assert any(author["name"] == "Victor Hugor" for author in body)
    assert any(author["name"] == "Camur De" for author in body)
