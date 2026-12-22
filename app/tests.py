from rest_framework import status
from rest_framework.test import APITestCase


class BookApiTests(APITestCase):
    def test_authors_and_books_can_be_created_and_listed(self):
        author_response = self.client.post(
            '/api/authors/',
            {'name': 'Octavia Butler', 'biography': ''},
            format='json',
        )
        self.assertEqual(author_response.status_code, status.HTTP_201_CREATED)
        author_id = author_response.data['id']

        book_response = self.client.post(
            '/api/books/',
            {
                'title': 'Kindred',
                'publication_date': '1979-06-01',
                'author': author_id,
            },
            format='json',
        )
        self.assertEqual(book_response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(book_response.data['author'], author_id)

        books_response = self.client.get('/api/books/')
        self.assertEqual(books_response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(books_response.data), 1)
