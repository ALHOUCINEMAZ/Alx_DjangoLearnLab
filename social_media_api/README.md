# Social Media API - Django REST Framework

A comprehensive social media API built with Django REST Framework featuring user authentication, posts, comments, likes, follows, and notifications.

## Features

### Custom User Model
- Extended from Django's `AbstractUser`
- Additional fields: `bio`, `profile_picture`, `following` (ManyToMany relationship)
- Non-symmetrical follow system (users can follow others without automatic reciprocation)

### Posts & Comments
- Full CRUD operations for posts and comments
- Permission-based access control (only authors can edit/delete their content)
- Automatic author assignment on creation
- Timestamps for creation and updates

### Advanced Features
- **Pagination**: All list endpoints return paginated results (10 items per page)
- **Search & Filtering**: Search posts by title or content
- **Ordering**: Customizable ordering for posts
- **User Feed**: Personalized feed showing posts from followed users
- **Likes System**: Like/unlike posts with duplicate prevention
- **Notifications**: Automatic notifications for likes and other interactions

## Installation

### Prerequisites
- Python 3.8+
- MySQL or PostgreSQL (for production)
- Virtual environment (recommended)

### Setup

1. **Clone the repository:**
```bash
git clone https://github.com/ALHOUCINEMAZ/Alx_DjangoLearnLab.git
cd Alx_DjangoLearnLab/social_media_api
```

2. **Create and activate virtual environment:**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Configure environment variables:**
Create a `.env` file in the project root:
```env
DJANGO_SECRET_KEY=your-secret-key
DEBUG=True
DB_NAME=your_db_name
DB_USER=your_db_user
DB_PASSWORD=your_db_password
DB_HOST=localhost
DB_PORT=3306
```

5. **Run migrations:**
```bash
python manage.py migrate
```

6. **Create superuser (optional):**
```bash
python manage.py createsuperuser
```

7. **Run development server:**
```bash
python manage.py runserver
```

The API will be available at `http://localhost:8000/`

## Testing

### Run All Tests
```bash
python manage.py test --settings=social_media_api.test_settings
```

### Run Specific Test Suites
```bash
# Test custom user model
python manage.py test accounts.tests --settings=social_media_api.test_settings

# Test posts functionality
python manage.py test posts.tests --settings=social_media_api.test_settings
```

### Test Coverage
- **Custom User Model**: 6 tests covering user creation, fields, and relationships
- **Post Model**: 2 tests covering creation and string representation
- **Comment Model**: 2 tests covering creation and string representation
- **Post API**: 9 tests covering CRUD operations, permissions, and search
- **Comment API**: 6 tests covering CRUD operations and permissions

**Total: 25 tests - All passing ✓**

## API Endpoints

### Authentication
- `POST /users/auth/register/` - Register new user
- `POST /users/auth/login/` - Login and get auth token
- `POST /users/auth/logout/` - Logout (invalidate token)

### Posts
- `GET /api/posts/` - List all posts (with pagination, search, ordering)
- `POST /api/posts/` - Create a new post (authenticated)
- `GET /api/posts/{id}/` - Retrieve a specific post
- `PUT /api/posts/{id}/` - Update a post (author only)
- `PATCH /api/posts/{id}/` - Partial update (author only)
- `DELETE /api/posts/{id}/` - Delete a post (author only)

### Comments
- `GET /api/comments/` - List all comments (with pagination)
- `POST /api/comments/` - Create a new comment (authenticated)
- `GET /api/comments/{id}/` - Retrieve a specific comment
- `PUT /api/comments/{id}/` - Update a comment (author only)
- `PATCH /api/comments/{id}/` - Partial update (author only)
- `DELETE /api/comments/{id}/` - Delete a comment (author only)

### Feed & Likes
- `GET /api/feed/` - Get personalized feed (authenticated)
- `POST /api/{post_id}/like/` - Like a post (authenticated)
- `POST /api/{post_id}/unlike/` - Unlike a post (authenticated)

See [API_DOCUMENTATION.md](API_DOCUMENTATION.md) for detailed endpoint documentation with examples.

## Project Structure

```
social_media_api/
├── accounts/               # Custom user model and authentication
│   ├── models.py          # User model with bio, profile_picture, following
│   ├── serializers.py     # User serializers
│   ├── views.py           # Authentication views
│   ├── urls.py            # Auth URL routing
│   └── tests.py           # User model tests
├── posts/                  # Posts and comments functionality
│   ├── models.py          # Post, Comment, Like models
│   ├── serializers.py     # Post and Comment serializers
│   ├── views.py           # ViewSets for CRUD operations
│   ├── permissions.py     # Custom permission classes
│   ├── urls.py            # Posts/Comments URL routing
│   └── tests.py           # Comprehensive API tests
├── notifications/          # Notification system
│   ├── models.py          # Notification model
│   └── views.py           # Notification views
├── social_media_api/       # Project configuration
│   ├── settings.py        # Main settings
│   ├── test_settings.py   # Test-specific settings
│   └── urls.py            # Main URL configuration
├── manage.py
├── requirements.txt
├── API_DOCUMENTATION.md   # Detailed API documentation
└── README.md              # This file
```

## Models

### User (Custom)
```python
class User(AbstractUser):
    bio = TextField(blank=True, null=True)
    profile_picture = ImageField(upload_to='profile_pics/', blank=True, null=True)
    following = ManyToManyField('self', blank=True, related_name='followed_by', symmetrical=False)
```

### Post
```python
class Post(Model):
    author = ForeignKey(User, on_delete=CASCADE, related_name='posts')
    title = CharField(max_length=255)
    content = TextField()
    created_at = DateTimeField(auto_now_add=True)
    updated_at = DateTimeField(auto_now=True)
```

### Comment
```python
class Comment(Model):
    post = ForeignKey(Post, on_delete=CASCADE, related_name='comments')
    author = ForeignKey(User, on_delete=CASCADE, related_name='comments')
    content = TextField()
    created_at = DateTimeField(auto_now_add=True)
    updated_at = DateTimeField(auto_now=True)
```

## Permissions

The API implements custom permission classes:

- **IsAuthenticatedOrReadOnly**: Unauthenticated users can read, but must be authenticated to create/update/delete
- **IsAuthorOrReadOnly**: Only the author can edit or delete their own posts/comments

## Configuration

### Pagination
Default page size: 10 items
Configured in `settings.py`:
```python
REST_FRAMEWORK = {
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 10,
}
```

### Search and Filtering
Posts support:
- **Search fields**: title, content
- **Ordering fields**: created_at, title

## Development

### Adding New Features
1. Create/modify models in the appropriate app
2. Create migrations: `python manage.py makemigrations`
3. Apply migrations: `python manage.py migrate`
4. Update serializers and views
5. Write tests
6. Update documentation

### Code Quality
- Follow PEP 8 style guide
- Write tests for all new features
- Document API endpoints
- Use meaningful commit messages

## Deployment

### Environment Variables for Production
```env
DEBUG=False
DJANGO_SECRET_KEY=your-production-secret-key
ALLOWED_HOSTS=your-domain.com
DATABASE_URL=your-database-url
SECURE_SSL_REDIRECT=True
```

### Static Files
```bash
python manage.py collectstatic
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Write/update tests
5. Submit a pull request

## License

This project is part of the ALX Django Learning Lab curriculum.

## Contact

For questions or support, please contact the repository owner.
