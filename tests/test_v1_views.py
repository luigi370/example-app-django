"""Tests for Post API views using pytest."""

import pytest
from django.urls import reverse
from rest_framework import status


@pytest.mark.django_db
class TestPostViews:
    """Tests for the Post API views."""

    def test_list_posts(self, authenticated_client, post, post_factory, user):
        """Test listing posts for a user."""
        post_factory(title="Another Post", user=user)

        url = reverse("example:post-list")
        response = authenticated_client.get(url)

        assert response.status_code == status.HTTP_200_OK
        assert len(response.data) == 2

    def test_list_posts_unauthenticated(self, api_client):
        """Test that unauthenticated users cannot list posts."""
        url = reverse("example:post-list")
        response = api_client.get(url)

        assert response.status_code == status.HTTP_401_UNAUTHORIZED

    def test_create_post(self, authenticated_client, user):
        """Test creating a post."""
        url = reverse("example:post-create")
        data = {"title": "New Post", "content": "New post content"}

        response = authenticated_client.post(url, data, format="json")

        assert response.status_code == status.HTTP_201_CREATED
        assert response.data["title"] == "New Post"
        assert response.data["content"] == "New post content"
        assert response.data["user_id"] == user.id

    def test_create_post_invalid_data(self, authenticated_client):
        """Test creating a post with invalid data."""
        url = reverse("example:post-create")
        data = {"title": ""}

        response = authenticated_client.post(url, data, format="json")

        assert response.status_code == status.HTTP_400_BAD_REQUEST

    def test_retrieve_post(self, authenticated_client, post):
        """Test retrieving a specific post."""
        url = reverse("example:post-retrieve", kwargs={"pk": post.id})
        response = authenticated_client.get(url)

        assert response.status_code == status.HTTP_200_OK
        assert response.data["id"] == post.id
        assert response.data["title"] == post.title

    def test_retrieve_post_not_found(self, authenticated_client):
        """Test retrieving a non-existent post."""
        url = reverse("example:post-retrieve", kwargs={"pk": 999})
        response = authenticated_client.get(url)

        assert response.status_code == status.HTTP_404_NOT_FOUND

    def test_retrieve_post_unauthorized(
        self, authenticated_client, other_user_post
    ):
        """Test retrieving a post owned by another user."""
        url = reverse("example:post-retrieve", kwargs={"pk": other_user_post.id})
        response = authenticated_client.get(url)

        assert response.status_code == status.HTTP_403_FORBIDDEN

    def test_update_post_put(self, authenticated_client, post):
        """Test updating a post with PUT."""
        url = reverse("example:post-update", kwargs={"pk": post.id})
        data = {"title": "Updated Post", "content": "Updated content"}

        response = authenticated_client.put(url, data, format="json")

        assert response.status_code == status.HTTP_200_OK
        assert response.data["title"] == "Updated Post"
        assert response.data["content"] == "Updated content"

    def test_update_post_patch(self, authenticated_client, post):
        """Test partially updating a post with PATCH."""
        url = reverse("example:post-update", kwargs={"pk": post.id})
        data = {"title": "Updated Title"}

        response = authenticated_client.patch(url, data, format="json")

        assert response.status_code == status.HTTP_200_OK
        assert response.data["title"] == "Updated Title"
        assert response.data["content"] == post.content

    def test_update_post_unauthorized(
        self, authenticated_client, other_user_post
    ):
        """Test updating a post owned by another user."""
        url = reverse("example:post-update", kwargs={"pk": other_user_post.id})
        data = {"title": "Updated Post"}

        response = authenticated_client.put(url, data, format="json")

        assert response.status_code == status.HTTP_403_FORBIDDEN

    def test_delete_post(self, authenticated_client, post):
        """Test deleting a post."""
        url = reverse("example:post-delete", kwargs={"pk": post.id})
        response = authenticated_client.delete(url)

        assert response.status_code == status.HTTP_204_NO_CONTENT

    def test_delete_post_unauthorized(
        self, authenticated_client, other_user_post
    ):
        """Test deleting a post owned by another user."""
        url = reverse("example:post-delete", kwargs={"pk": other_user_post.id})
        response = authenticated_client.delete(url)

        assert response.status_code == status.HTTP_403_FORBIDDEN

    def test_delete_post_not_found(self, authenticated_client):
        """Test deleting a non-existent post."""
        url = reverse("example:post-delete", kwargs={"pk": 999})
        response = authenticated_client.delete(url)

        assert response.status_code == status.HTTP_404_NOT_FOUND
