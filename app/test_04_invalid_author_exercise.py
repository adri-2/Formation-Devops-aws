"""
Exercice 4 - REJETER UN LIVRE AVEC UN AUTEUR INEXISTANT

Objectif :
Verifier qu'un utilisateur ne peut pas creer un livre avec un auteur invalide.

A faire :
1. Marquer la fonction avec @pytest.mark.django_db.
2. Choisir un identifiant qui n'existe pas, par exemple 999999.
3. Envoyer un POST vers /api/books/ avec cette valeur comme author.
4. Verifier que le statut est 400 (bad request).
5. Verifier que la cle "author" est presente dans response.json().
6. Verifier qu'aucun livre n'a ete cree.

Conseils :
- body = response.json()
- assert "author" in body
- assert Book.objects.count() == 0

Lancer votre test :
    python -m pytest app/test_04_invalid_author_exercise.py -v
"""

import pytest
from rest_framework import status

from app.models import Book


@pytest.mark.django_db
def test_reject_unknown_author(client):
    data = {
        "title": "Livre sans auteur",
        "publication_date": "2026-01-01",
        "author": 999999,
    }

    response = client.post(
        "/api/books/",
        data,
        content_type="application/json",
    )

    assert response.status_code == status.HTTP_400_BAD_REQUEST
    body = response.json()
    assert "author" in body
    assert Book.objects.count() == 0

