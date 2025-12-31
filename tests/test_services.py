"""Tests for Post services using pytest."""

import pytest

from example.api.v1.dtos.post_dto import CreatePostDto, UpdatePostDto
from example.exceptions.post_exceptions import (
    PostNotFoundError,
    PostUnauthorizedAccessError,
)
from example.models.post import Post


@pytest.mark.django_db
class TestPostService:
    """Tests for the PostService class."""

    def test_get_posts_for_user(self, post_service, user, other_user, post, post_factory):
        """Test getting all posts for a specific user."""
        post_factory(title="Another Post", user=user)
        post_factory(title="Other User Post", user=other_user)

        posts = post_service.get_posts_for_user(user.id)

        assert len(posts) == 2
        assert post.title in [post.title for post in posts]
        assert "Another Post" in [post.title for post in posts]
        assert "Other User Post" not in [post.title for post in posts]

    def test_get_post_by_id(self, post_service, user, post):
        """Test getting a specific post by ID."""
        retrieved_post = post_service.get_post_by_id(post.id, user)

        assert retrieved_post.id == post.id
        assert retrieved_post.title == post.title
        assert retrieved_post.user_id == user.id

    def test_get_post_by_id_not_found(self, post_service, user):
        """Test getting a non-existent post."""
        with pytest.raises(PostNotFoundError):
            post_service.get_post_by_id(999, user)

    def test_get_post_by_id_unauthorized(self, post_service, user, other_user_post):
        """Test getting a post owned by another user."""
        with pytest.raises(PostUnauthorizedAccessError):
            post_service.get_post_by_id(other_user_post.id, user)

    def test_create_post(self, post_service, user):
        """Test creating a new post."""
        post_data = CreatePostDto(
            title="New Post", content="New post content"
        )

        created_post = post_service.create_post(post_data, user.id)

        assert created_post.title == "New Post"
        assert created_post.content == "New post content"
        assert created_post.user_id == user.id

        assert Post.objects.count() == 1

    def test_update_post_owner(self, post_service, user, post):
        """Test updating a post by its owner."""
        post_data = UpdatePostDto(
            title="Updated Post", content="Updated post content"
        )

        updated_post = post_service.update_post(post.id, post_data, user)

        assert updated_post.title == "Updated Post"
        assert updated_post.content == "Updated post content"

        post.refresh_from_db()
        assert post.title == "Updated Post"
        assert post.content == "Updated post content"

    def test_update_post_partial(self, post_service, user, post):
        """Test partial update of a post."""
        original_content = post.content
        post_data = UpdatePostDto(title="Updated Title Only")

        updated_post = post_service.update_post(post.id, post_data, user)

        assert updated_post.title == "Updated Title Only"
        assert updated_post.content == original_content

    def test_update_post_non_owner(self, post_service, other_user, post):
        """Test updating a post by a non-owner."""
        post_data = UpdatePostDto(
            title="Updated Post", content="Updated post content"
        )

        with pytest.raises(PostUnauthorizedAccessError):
            post_service.update_post(post.id, post_data, other_user)

        post.refresh_from_db()
        assert post.title == "Test Post"

    def test_update_post_not_found(self, post_service, user):
        """Test updating a non-existent post."""
        post_data = UpdatePostDto(
            title="Updated Post", content="Updated post content"
        )

        with pytest.raises(PostNotFoundError):
            post_service.update_post(999, post_data, user)

    def test_delete_post_owner(self, post_service, user, post):
        """Test deleting a post by its owner."""
        result = post_service.delete_post(post.id, user)

        assert result is True
        assert Post.objects.count() == 0
        with pytest.raises(Post.DoesNotExist):
            Post.objects.get(pk=post.id)

    def test_delete_post_non_owner(self, post_service, other_user, post):
        """Test deleting a post by a non-owner."""
        with pytest.raises(PostUnauthorizedAccessError):
            post_service.delete_post(post.id, other_user)

        assert Post.objects.count() == 1
        assert Post.objects.get(pk=post.id).title == "Test Post"

    def test_delete_post_not_found(self, post_service, user):
        """Test deleting a non-existent post."""
        with pytest.raises(PostNotFoundError):
            post_service.delete_post(999, user)
