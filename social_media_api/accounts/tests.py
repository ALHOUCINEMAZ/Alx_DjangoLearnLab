from django.test import TestCase
from django.contrib.auth import get_user_model

User = get_user_model()


class CustomUserModelTest(TestCase):
    """Test cases for custom User model"""
    
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123',
            email='test@example.com'
        )
        
    def test_user_creation(self):
        """Test creating a user"""
        self.assertEqual(self.user.username, 'testuser')
        self.assertEqual(self.user.email, 'test@example.com')
        self.assertTrue(self.user.check_password('testpass123'))
        
    def test_user_has_bio_field(self):
        """Test that user model has bio field"""
        self.user.bio = 'Test bio'
        self.user.save()
        self.assertEqual(self.user.bio, 'Test bio')
        
    def test_user_has_profile_picture_field(self):
        """Test that user model has profile_picture field"""
        self.assertIsNone(self.user.profile_picture.name)
        
    def test_user_has_following_field(self):
        """Test that user model has following (followers-related) field"""
        other_user = User.objects.create_user(
            username='otheruser',
            password='testpass123'
        )
        self.user.following.add(other_user)
        self.assertEqual(self.user.following.count(), 1)
        self.assertIn(other_user, self.user.following.all())
        
    def test_following_is_not_symmetrical(self):
        """Test that following relationship is not symmetrical"""
        other_user = User.objects.create_user(
            username='otheruser',
            password='testpass123'
        )
        self.user.following.add(other_user)
        # If user follows other_user, other_user should not automatically follow user
        self.assertNotIn(self.user, other_user.following.all())
        # But user should be in other_user's followers (followed_by)
        self.assertIn(self.user, other_user.followed_by.all())
        
    def test_user_str_representation(self):
        """Test user string representation"""
        self.assertEqual(str(self.user), 'testuser')
