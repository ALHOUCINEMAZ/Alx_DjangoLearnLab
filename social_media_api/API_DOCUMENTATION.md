# Social Media API Documentation

## Overview
This API provides endpoints for a social media platform with user management, posts, comments, likes, follows, and notifications.

## Base URL
- Development: `http://localhost:8000/api/`
- Production: Your deployed URL

## Authentication
Most endpoints require authentication using Token-based authentication.

### Get Authentication Token
**Endpoint:** `POST /users/auth/login/`

**Request Body:**
```json
{
  "username": "your_username",
  "password": "your_password"
}
```

**Response:**
```json
{
  "token": "your_auth_token_here"
}
```

**Usage:**
Include the token in the `Authorization` header for authenticated requests:
```
Authorization: Token your_auth_token_here
```

---

## Posts Endpoints

### List All Posts
**Endpoint:** `GET /api/posts/`

**Authentication:** Not required (read-only)

**Query Parameters:**
- `page` (optional): Page number for pagination
- `search` (optional): Search posts by title or content
- `ordering` (optional): Order by field (e.g., `created_at`, `-created_at`, `title`)

**Example Request:**
```
GET /api/posts/?search=django&ordering=-created_at&page=1
```

**Response:**
```json
{
  "count": 100,
  "next": "http://localhost:8000/api/posts/?page=2",
  "previous": null,
  "results": [
    {
      "id": 1,
      "author": "john_doe",
      "title": "My First Post",
      "content": "This is the content of my first post.",
      "created_at": "2024-01-15T10:30:00Z",
      "updated_at": "2024-01-15T10:30:00Z"
    }
  ]
}
```

### Create a Post
**Endpoint:** `POST /api/posts/`

**Authentication:** Required

**Request Body:**
```json
{
  "title": "My New Post",
  "content": "This is the content of my new post."
}
```

**Response:** `201 Created`
```json
{
  "id": 2,
  "author": "john_doe",
  "title": "My New Post",
  "content": "This is the content of my new post.",
  "created_at": "2024-01-15T11:00:00Z",
  "updated_at": "2024-01-15T11:00:00Z"
}
```

### Retrieve a Single Post
**Endpoint:** `GET /api/posts/{id}/`

**Authentication:** Not required

**Response:**
```json
{
  "id": 1,
  "author": "john_doe",
  "title": "My First Post",
  "content": "This is the content of my first post.",
  "created_at": "2024-01-15T10:30:00Z",
  "updated_at": "2024-01-15T10:30:00Z"
}
```

### Update a Post
**Endpoint:** `PUT /api/posts/{id}/`

**Authentication:** Required (must be the author)

**Request Body:**
```json
{
  "title": "Updated Title",
  "content": "Updated content."
}
```

**Response:** `200 OK`
```json
{
  "id": 1,
  "author": "john_doe",
  "title": "Updated Title",
  "content": "Updated content.",
  "created_at": "2024-01-15T10:30:00Z",
  "updated_at": "2024-01-15T12:00:00Z"
}
```

**Error Response (Not Author):** `403 Forbidden`
```json
{
  "detail": "You do not have permission to perform this action."
}
```

### Partial Update a Post
**Endpoint:** `PATCH /api/posts/{id}/`

**Authentication:** Required (must be the author)

**Request Body:**
```json
{
  "title": "New Title Only"
}
```

**Response:** `200 OK`

### Delete a Post
**Endpoint:** `DELETE /api/posts/{id}/`

**Authentication:** Required (must be the author)

**Response:** `204 No Content`

**Error Response (Not Author):** `403 Forbidden`

---

## Comments Endpoints

### List All Comments
**Endpoint:** `GET /api/comments/`

**Authentication:** Not required

**Query Parameters:**
- `page` (optional): Page number for pagination

**Response:**
```json
{
  "count": 50,
  "next": "http://localhost:8000/api/comments/?page=2",
  "previous": null,
  "results": [
    {
      "id": 1,
      "author": "jane_doe",
      "post": 1,
      "content": "Great post!",
      "created_at": "2024-01-15T10:45:00Z",
      "updated_at": "2024-01-15T10:45:00Z"
    }
  ]
}
```

### Create a Comment
**Endpoint:** `POST /api/comments/`

**Authentication:** Required

**Request Body:**
```json
{
  "post": 1,
  "content": "This is my comment on the post."
}
```

**Response:** `201 Created`
```json
{
  "id": 2,
  "author": "john_doe",
  "post": 1,
  "content": "This is my comment on the post.",
  "created_at": "2024-01-15T11:30:00Z",
  "updated_at": "2024-01-15T11:30:00Z"
}
```

### Retrieve a Single Comment
**Endpoint:** `GET /api/comments/{id}/`

**Authentication:** Not required

**Response:**
```json
{
  "id": 1,
  "author": "jane_doe",
  "post": 1,
  "content": "Great post!",
  "created_at": "2024-01-15T10:45:00Z",
  "updated_at": "2024-01-15T10:45:00Z"
}
```

### Update a Comment
**Endpoint:** `PUT /api/comments/{id}/`

**Authentication:** Required (must be the author)

**Request Body:**
```json
{
  "post": 1,
  "content": "Updated comment content."
}
```

**Response:** `200 OK`

### Delete a Comment
**Endpoint:** `DELETE /api/comments/{id}/`

**Authentication:** Required (must be the author)

**Response:** `204 No Content`

---

## Feed Endpoint

### Get User Feed
**Endpoint:** `GET /api/feed/`

**Authentication:** Required

**Description:** Returns posts from users that the authenticated user follows, plus their own posts, ordered by most recent first.

**Response:**
```json
[
  {
    "id": 5,
    "author": "followed_user",
    "title": "Recent Post from Followed User",
    "content": "Content here...",
    "created_at": "2024-01-15T14:00:00Z",
    "updated_at": "2024-01-15T14:00:00Z"
  },
  {
    "id": 3,
    "author": "john_doe",
    "title": "My Own Post",
    "content": "My content...",
    "created_at": "2024-01-15T13:00:00Z",
    "updated_at": "2024-01-15T13:00:00Z"
  }
]
```

---

## Like Endpoints

### Like a Post
**Endpoint:** `POST /api/{post_id}/like/`

**Authentication:** Required

**Response:** `200 OK`
```json
{
  "detail": "Post liked successfully."
}
```

**Error Response (Already Liked):** `400 Bad Request`
```json
{
  "detail": "You have already liked this post."
}
```

### Unlike a Post
**Endpoint:** `POST /api/{post_id}/unlike/`

**Authentication:** Required

**Response:** `200 OK`
```json
{
  "detail": "Post unliked successfully!"
}
```

**Error Response (Not Liked):** `400 Bad Request`
```json
{
  "detail": "You haven't liked this post."
}
```

---

## Filtering and Search

### Search Posts
Use the `search` query parameter to search posts by title or content:

```
GET /api/posts/?search=django
```

This will return posts that contain "django" in either the title or content.

### Ordering Posts
Use the `ordering` query parameter to order posts:

```
GET /api/posts/?ordering=-created_at  # Newest first (default)
GET /api/posts/?ordering=created_at   # Oldest first
GET /api/posts/?ordering=title        # Alphabetical by title
GET /api/posts/?ordering=-title       # Reverse alphabetical
```

### Combining Filters
You can combine multiple query parameters:

```
GET /api/posts/?search=python&ordering=-created_at&page=2
```

---

## Pagination

All list endpoints support pagination with 10 items per page by default.

**Response Format:**
```json
{
  "count": 100,           // Total number of items
  "next": "URL",          // URL for next page (null if last page)
  "previous": "URL",      // URL for previous page (null if first page)
  "results": [...]        // Array of items for current page
}
```

**Navigate Pages:**
```
GET /api/posts/?page=1   # First page
GET /api/posts/?page=2   # Second page
```

---

## Error Responses

### 400 Bad Request
Invalid data in request body.

### 401 Unauthorized
Missing or invalid authentication token.

### 403 Forbidden
Authenticated but not authorized to perform the action (e.g., trying to edit someone else's post).

### 404 Not Found
Requested resource does not exist.

---

## Models

### Post Model
- `id`: Integer (auto-generated)
- `author`: ForeignKey to User
- `title`: String (max 255 characters)
- `content`: Text
- `created_at`: DateTime (auto-generated)
- `updated_at`: DateTime (auto-updated)

### Comment Model
- `id`: Integer (auto-generated)
- `post`: ForeignKey to Post
- `author`: ForeignKey to User
- `content`: Text
- `created_at`: DateTime (auto-generated)
- `updated_at`: DateTime (auto-updated)

### User Model (Custom)
- Extends Django's AbstractUser
- Additional fields:
  - `bio`: Text (optional)
  - `profile_picture`: Image (optional)
  - `followers`: ManyToMany to User (not symmetrical)

---

## Example Workflows

### Creating and Managing a Post

1. **Login to get token:**
```bash
curl -X POST http://localhost:8000/users/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"username": "john", "password": "password123"}'
```

2. **Create a post:**
```bash
curl -X POST http://localhost:8000/api/posts/ \
  -H "Authorization: Token YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"title": "My Post", "content": "Hello world!"}'
```

3. **Update the post:**
```bash
curl -X PUT http://localhost:8000/api/posts/1/ \
  -H "Authorization: Token YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"title": "Updated Title", "content": "Updated content"}'
```

4. **Delete the post:**
```bash
curl -X DELETE http://localhost:8000/api/posts/1/ \
  -H "Authorization: Token YOUR_TOKEN"
```

### Commenting on a Post

1. **Create a comment:**
```bash
curl -X POST http://localhost:8000/api/comments/ \
  -H "Authorization: Token YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"post": 1, "content": "Great post!"}'
```

2. **Update your comment:**
```bash
curl -X PUT http://localhost:8000/api/comments/1/ \
  -H "Authorization: Token YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"post": 1, "content": "Updated comment"}'
```

### Searching and Filtering

**Search for posts about Django:**
```bash
curl http://localhost:8000/api/posts/?search=django
```

**Get newest posts:**
```bash
curl http://localhost:8000/api/posts/?ordering=-created_at
```

**Get user feed:**
```bash
curl http://localhost:8000/api/feed/ \
  -H "Authorization: Token YOUR_TOKEN"
```

---

## Notes

- All timestamps are in UTC and follow ISO 8601 format
- The `author` field is automatically set to the authenticated user when creating posts or comments
- Only the author of a post or comment can update or delete it
- Posts and comments are ordered by creation date (newest first) by default
- The API uses token-based authentication - include the token in the Authorization header
