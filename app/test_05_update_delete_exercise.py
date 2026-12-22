"""
Exercice 5 - MODIFIER PUIS SUPPRIMER UN AUTEUR

A faire :
1. Marquer la fonction avec @pytest.mark.django_db.
2. Creer un auteur avec Author.objects.create().
3. Construire son URL : f"/api/authors/{author.pk}/".
4. Envoyer un PATCH avec le nouveau nom.
5. Verifier le statut 200.
6. Rafraichir l'objet avec author.refresh_from_db().
7. Verifier que le nom a ete modifie.
8. Envoyer un DELETE vers la meme URL.
9. Verifier le statut 204.
10. Verifier que Author.objects.filter(pk=author.pk).exists() vaut False.

Conseils :
- client.patch(url, data, content_type="application/json")
- 204 signifie "action reussie, sans contenu"
- response.status_code peut etre consulte meme si response.json() n'est pas possible

Lancer votre test :
    python -m pytest app/test_05_update_delete_exercise.py -v
"""

import pytest
from rest_framework import status

from app.models import Author


@pytest.mark.django_db
def test_update_then_delete_author(client):
    author = Author.objects.create(
        name="Ancien nom",
        biography="Biographie.",
    )
    url = f"/api/authors/{author.pk}/"

    response = client.patch(
        url,
        {"name": "Nouveau nom"},
        content_type="application/json",
    )

    assert response.status_code == status.HTTP_200_OK
    author.refresh_from_db()
    assert author.name == "Nouveau nom"

    response = client.delete(url)
    assert response.status_code == status.HTTP_204_NO_CONTENT
    assert Author.objects.filter(pk=author.pk).exists() is False

