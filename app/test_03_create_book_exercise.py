"""
Exercice 3 - CREER UN LIVRE AVEC SON AUTEUR

A faire :
1. Marquer la fonction avec @pytest.mark.django_db.
2. Creer un auteur avec Author.objects.create(...).
3. Envoyer un POST vers /api/books/ avec :
   title, publication_date et author.
4. Attention : "author" doit contenir l'identifiant de l'auteur, pas l'objet.
5. Verifier le statut 201.
6. Verifier le titre, la date et l'auteur dans response.json().
7. Recuperer le livre avec Book.objects.get().
8. Verifier que book.author est bien l'auteur cree.

Conseils :
- data = {"title": "...", "publication_date": "1979-06-01", "author": author.pk}
- client.post(..., data, content_type="application/json")
- DRF convertira la date au format retourne.

Lancer votre test :
    python -m pytest app/test_03_create_book_exercise.py -v
"""

import pytest
from rest_framework import status

from app.models import Author, Book


@pytest.mark.django_db
def test_create_book(client):
    author = Author.objects.create(
        name="George Orwell",
        biography="Ecrivain britannique.",
    )
    data = {
        "title": "1984",
        "publication_date": "1979-06-01",
        "author": author.pk,
    }

    response = client.post(
        "/api/books/",
        data,
        content_type="application/json",
    )

    assert response.status_code == status.HTTP_201_CREATED
    body = response.json()
    assert body["title"] == "1984"
    assert body["publication_date"] == "1979-06-01"
    assert body["author"] == author.pk

    book = Book.objects.get()
    assert book.author == author

