from django.test import TestCase
from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from .models import Post, Comment
from django.urls import reverse

User = get_user_model()


class PostModelTest(TestCase):
    """Test cases for Post model"""
    
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123',
            email='test@example.com'
        )
        
    def test_post_creation(self):
        """Test creating a post"""
        post = Post.objects.create(
            author=self.user,
            title='Test Post',
            content='Test content'
        )
        self.assertEqual(post.title, 'Test Post')
        self.assertEqual(post.content, 'Test content')
        self.assertEqual(post.author, self.user)
        self.assertIsNotNone(post.created_at)
        self.assertIsNotNone(post.updated_at)
        
    def test_post_str_representation(self):
        """Test post string representation"""
        post = Post.objects.create(
            author=self.user,
            title='Test Post',
            content='Test content'
        )
        self.assertEqual(str(post), 'Test Post')


class CommentModelTest(TestCase):
    """Test cases for Comment model"""
    
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.post = Post.objects.create(
            author=self.user,
            title='Test Post',
            content='Test content'
        )
        
    def test_comment_creation(self):
        """Test creating a comment"""
        comment = Comment.objects.create(
            post=self.post,
            author=self.user,
            content='Test comment'
        )
        self.assertEqual(comment.content, 'Test comment')
        self.assertEqual(comment.post, self.post)
        self.assertEqual(comment.author, self.user)
        self.assertIsNotNone(comment.created_at)
        self.assertIsNotNone(comment.updated_at)
        
    def test_comment_str_representation(self):
        """Test comment string representation"""
        comment = Comment.objects.create(
            post=self.post,
            author=self.user,
            content='Test comment'
        )
        expected_str = f"Comment by {self.user.username} on {self.post.title}"
        self.assertEqual(str(comment), expected_str)


class PostAPITest(APITestCase):
    """Test cases for Post API endpoints"""
    
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.other_user = User.objects.create_user(
            username='otheruser',
            password='testpass123'
        )
        
    def test_create_post_authenticated(self):
        """Test creating a post when authenticated"""
        self.client.force_authenticate(user=self.user)
        data = {
            'title': 'Test Post',
            'content': 'Test content'
        }
        response = self.client.post('/api/posts/', data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Post.objects.count(), 1)
        self.assertEqual(Post.objects.get().author, self.user)
        
    def test_create_post_unauthenticated(self):
        """Test creating a post when not authenticated"""
        data = {
            'title': 'Test Post',
            'content': 'Test content'
        }
        response = self.client.post('/api/posts/', data)
        # DRF returns 403 Forbidden when IsAuthenticatedOrReadOnly denies access
        self.assertIn(response.status_code, [status.HTTP_401_UNAUTHORIZED, status.HTTP_403_FORBIDDEN])
        
    def test_list_posts(self):
        """Test listing posts"""
        Post.objects.create(
            author=self.user,
            title='Post 1',
            content='Content 1'
        )
        Post.objects.create(
            author=self.user,
            title='Post 2',
            content='Content 2'
        )
        response = self.client.get('/api/posts/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 2)
        
    def test_update_own_post(self):
        """Test updating own post"""
        post = Post.objects.create(
            author=self.user,
            title='Original Title',
            content='Original Content'
        )
        self.client.force_authenticate(user=self.user)
        data = {
            'title': 'Updated Title',
            'content': 'Updated Content'
        }
        response = self.client.put(f'/api/posts/{post.id}/', data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        post.refresh_from_db()
        self.assertEqual(post.title, 'Updated Title')
        
    def test_update_others_post(self):
        """Test that user cannot update another user's post"""
        post = Post.objects.create(
            author=self.other_user,
            title='Original Title',
            content='Original Content'
        )
        self.client.force_authenticate(user=self.user)
        data = {
            'title': 'Updated Title',
            'content': 'Updated Content'
        }
        response = self.client.put(f'/api/posts/{post.id}/', data)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        
    def test_delete_own_post(self):
        """Test deleting own post"""
        post = Post.objects.create(
            author=self.user,
            title='Test Post',
            content='Test Content'
        )
        self.client.force_authenticate(user=self.user)
        response = self.client.delete(f'/api/posts/{post.id}/')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Post.objects.count(), 0)
        
    def test_delete_others_post(self):
        """Test that user cannot delete another user's post"""
        post = Post.objects.create(
            author=self.other_user,
            title='Test Post',
            content='Test Content'
        )
        self.client.force_authenticate(user=self.user)
        response = self.client.delete(f'/api/posts/{post.id}/')
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        self.assertEqual(Post.objects.count(), 1)
        
    def test_search_posts(self):
        """Test searching posts by title or content"""
        Post.objects.create(
            author=self.user,
            title='Django Tutorial',
            content='Learn Django'
        )
        Post.objects.create(
            author=self.user,
            title='Python Guide',
            content='Python basics'
        )
        response = self.client.get('/api/posts/?search=Django')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)


class CommentAPITest(APITestCase):
    """Test cases for Comment API endpoints"""
    
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.other_user = User.objects.create_user(
            username='otheruser',
            password='testpass123'
        )
        self.post = Post.objects.create(
            author=self.user,
            title='Test Post',
            content='Test content'
        )
        
    def test_create_comment_authenticated(self):
        """Test creating a comment when authenticated"""
        self.client.force_authenticate(user=self.user)
        data = {
            'post': self.post.id,
            'content': 'Test comment'
        }
        response = self.client.post('/api/comments/', data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Comment.objects.count(), 1)
        self.assertEqual(Comment.objects.get().author, self.user)
        
    def test_create_comment_unauthenticated(self):
        """Test creating a comment when not authenticated"""
        data = {
            'post': self.post.id,
            'content': 'Test comment'
        }
        response = self.client.post('/api/comments/', data)
        # DRF returns 403 Forbidden when IsAuthenticatedOrReadOnly denies access
        self.assertIn(response.status_code, [status.HTTP_401_UNAUTHORIZED, status.HTTP_403_FORBIDDEN])
        
    def test_list_comments(self):
        """Test listing comments"""
        Comment.objects.create(
            post=self.post,
            author=self.user,
            content='Comment 1'
        )
        Comment.objects.create(
            post=self.post,
            author=self.user,
            content='Comment 2'
        )
        response = self.client.get('/api/comments/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 2)
        
    def test_update_own_comment(self):
        """Test updating own comment"""
        comment = Comment.objects.create(
            post=self.post,
            author=self.user,
            content='Original comment'
        )
        self.client.force_authenticate(user=self.user)
        data = {
            'post': self.post.id,
            'content': 'Updated comment'
        }
        response = self.client.put(f'/api/comments/{comment.id}/', data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        comment.refresh_from_db()
        self.assertEqual(comment.content, 'Updated comment')
        
    def test_update_others_comment(self):
        """Test that user cannot update another user's comment"""
        comment = Comment.objects.create(
            post=self.post,
            author=self.other_user,
            content='Original comment'
        )
        self.client.force_authenticate(user=self.user)
        data = {
            'post': self.post.id,
            'content': 'Updated comment'
        }
        response = self.client.put(f'/api/comments/{comment.id}/', data)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        
    def test_delete_own_comment(self):
        """Test deleting own comment"""
        comment = Comment.objects.create(
            post=self.post,
            author=self.user,
            content='Test comment'
        )
        self.client.force_authenticate(user=self.user)
        response = self.client.delete(f'/api/comments/{comment.id}/')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Comment.objects.count(), 0)
        
    def test_delete_others_comment(self):
        """Test that user cannot delete another user's comment"""
        comment = Comment.objects.create(
            post=self.post,
            author=self.other_user,
            content='Test comment'
        )
        self.client.force_authenticate(user=self.user)
        response = self.client.delete(f'/api/comments/{comment.id}/')
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        self.assertEqual(Comment.objects.count(), 1)
