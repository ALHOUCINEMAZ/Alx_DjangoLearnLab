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
        
    def test_user_has_followers_field(self):
        """Test that user model has followers field"""
        other_user = User.objects.create_user(
            username='otheruser',
            password='testpass123'
        )
        self.user.followers.add(other_user)
        self.assertEqual(self.user.followers.count(), 1)
        self.assertIn(other_user, self.user.followers.all())
        
    def test_followers_is_not_symmetrical(self):
        """Test that followers relationship is not symmetrical"""
        other_user = User.objects.create_user(
            username='otheruser',
            password='testpass123'
        )
        # If other_user is in user's followers, user should not be in other_user's followers
        self.user.followers.add(other_user)
        self.assertNotIn(self.user, other_user.followers.all())
        # But user should be in other_user's following (related_name)
        self.assertIn(self.user, other_user.following.all())
        
    def test_user_str_representation(self):
        """Test user string representation"""
        self.assertEqual(str(self.user), 'testuser')
