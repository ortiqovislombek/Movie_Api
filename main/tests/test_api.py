from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from rest_framework import status
from main.models import Movie, Category,Rating,Comment


class RegisterTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.url = '/api/v1/register/'
    
    def test_register_success(self):
       
        data = {'username': 'newuser', 'email': 'new@mail.com', 'password': 'pass123'}
        response = self.client.post(self.url, data, format='json')
        self.assertEqual(response.status_code, 201)
        self.assertEqual(User.objects.count(), 1)
    
    def test_register_duplicate(self):
        
        User.objects.create_user(username='existing', password='pass')
        data = {'username': 'existing', 'email': 'test@mail.com', 'password': 'pass123'}
        response = self.client.post(self.url, data, format='json')
        self.assertEqual(response.status_code, 400)
    
    def test_register_short_password(self):
        
        data = {'username': 'new', 'email': 'new@mail.com', 'password': '123'}
        response = self.client.post(self.url, data, format='json')
        self.assertEqual(response.status_code, 400)


class LoginTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.url = '/api/v1/login/'
        self.user = User.objects.create_user(username='testuser', password='testpass')
    
    def test_login_success(self):
        
        data = {'username': 'testuser', 'password': 'testpass'}
        response = self.client.post(self.url, data, format='json')
        self.assertEqual(response.status_code, 200)
        self.assertIn('access', response.data)
    
    def test_login_wrong_password(self):
        
        data = {'username': 'testuser', 'password': 'wrong'}
        response = self.client.post(self.url, data, format='json')
        self.assertEqual(response.status_code, 401)
    
    def test_login_wrong_username(self):
        
        data = {'username': 'wrong', 'password': 'testpass'}
        response = self.client.post(self.url, data, format='json')
        self.assertEqual(response.status_code, 401)
 
class MovieTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='user', password='user123')
        self.admin = User.objects.create_superuser(username='admin', password='admin123')
        self.category = Category.objects.create(name='Action')
        self.movie = Movie.objects.create(
            title='Test Movie',
            description='Test',
            release_date='2024-01-01',
            duration=120,
            director='Director'
        )
        self.movie.categories.add(self.category)
        self.url = '/api/v1/movies/'
    
    def test_get_movies(self):
        
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)
    
    def test_create_movie_admin(self):
        
        self.client.force_authenticate(user=self.admin)
        data = {
            'title': 'New Movie',
            'description': 'Desc',
            'release_date': '2024-01-01',
            'duration': 100,
            'director': 'Dir',
            'categories': [self.category.id]
        }
        response = self.client.post(self.url, data, format='json')
        self.assertEqual(response.status_code, 201)
        self.assertEqual(Movie.objects.count(), 2)
    
    def test_create_movie_user(self):
        
        self.client.force_authenticate(user=self.user)
        data = {
            'title': 'New Movie',
            'description': 'Desc',
            'release_date': '2024-01-01',
            'duration': 100,
            'director': 'Dir',
            'categories': [self.category.id]
        }
        response = self.client.post(self.url, data, format='json')
        self.assertEqual(response.status_code, 403)
    
    def test_update_movie_admin(self):
        
        self.client.force_authenticate(user=self.admin)
        response = self.client.patch(f'{self.url}{self.movie.id}/', {'title': 'Updated'}, format='json')
        self.assertEqual(response.status_code, 200)
    
    def test_delete_movie_admin(self):
        
        self.client.force_authenticate(user=self.admin)
        response = self.client.delete(f'{self.url}{self.movie.id}/')
        self.assertEqual(response.status_code, 204)        
       
       
       
class CommentTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='user', password='user123')
        self.movie = Movie.objects.create(
            title='Test Movie',
            description='Test',
            release_date='2024-01-01',
            duration=120,
            director='Director'
        )
        self.url = '/api/v1/comments/'
    
    def test_get_comments(self):
        
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)
    
    def test_create_comment_authenticated(self):
        
        self.client.force_authenticate(user=self.user)
        data = {'movie': self.movie.id, 'text': 'Good movie!'}
        response = self.client.post(self.url, data, format='json')
        self.assertEqual(response.status_code, 201)
        self.assertEqual(Comment.objects.count(), 1)
    
    def test_create_comment_unauthenticated(self):
        
        data = {'movie': self.movie.id, 'text': 'Good movie!'}
        response = self.client.post(self.url, data, format='json')
        self.assertEqual(response.status_code, 401)
    
    def test_filter_by_movie(self):
        
        self.client.force_authenticate(user=self.user)
        self.client.post(self.url, {'movie': self.movie.id, 'text': 'Comment 1'}, format='json')
        self.client.post(self.url, {'movie': self.movie.id, 'text': 'Comment 2'}, format='json')
        
        response = self.client.get(self.url, {'movie': self.movie.id})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data['results']), 2)        
        
        


class RatingTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='user', password='user123')
        self.movie = Movie.objects.create(
            title='Test Movie',
            description='Test',
            release_date='2024-01-01',
            duration=120,
            director='Director'
        )
        self.url = '/api/v1/ratings/'
    
    def test_get_ratings(self):
        
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)
    
    def test_create_like(self):
        
        self.client.force_authenticate(user=self.user)
        response = self.client.post(self.url, {'movie': self.movie.id, 'rating': 'like'}, format='json')
        self.assertEqual(response.status_code, 201)
    
    def test_create_rating_unauthenticated(self):
        
        response = self.client.post(self.url, {'movie': self.movie.id, 'rating': 'like'}, format='json')
        self.assertEqual(response.status_code, 401)        