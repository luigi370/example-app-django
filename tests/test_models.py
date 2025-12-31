"""Tests for Post model using pytest."""

import pytest
from django.core.exceptions import ValidationError
from django.db import IntegrityError
from model_bakery import baker

from example.models.post import Post


@pytest.mark.django_db
class TestPostModel:
    """Tests for the Post model."""

    def test_post_creation(self, user, post_factory, post):
        """Test that a post can be created with valid data."""
        post = post_factory(
            title="Test Post",
            content="This is a test post",
            user=user,
        )

        assert post.title == "Test Post"
        assert post.content == "This is a test post"
        assert post.user == user
        assert post.created_at is not None
        assert post.updated_at is not None

    def test_post_string_representation(self, post_factory):
        """Test the string representation of a post."""
        created_post = post_factory(title="Test Post Title")
        assert str(created_post) == "Test Post Title"

    def test_timestamps_auto_creation(self, post_factory, post):
        """Test that created_at and updated_at fields are automatically set."""
        post = post_factory()

        assert post.created_at is not None
        assert post.updated_at is not None
        assert (post.updated_at - post.created_at).total_seconds() < 1

    def test_user_required(self):
        """Test that a post cannot be created without a user."""
        with pytest.raises(IntegrityError):
            Post.objects.create(title="Post without user", content="Some content")

    def test_title_required(self, user):
        """Test that a post cannot be created without a title."""
        with pytest.raises(ValidationError):
            post = baker.prepare(Post, title=None, content="Some content", user=user)
            post.full_clean()

    def test_content_required(self, user):
        """Test that a post cannot be created without content."""
        with pytest.raises(ValidationError):
            post = baker.prepare(Post, title="Test", content=None, user=user)
            post.full_clean()

    def test_title_max_length(self, user):
        """Test that a title exceeding the maximum length raises a validation error."""
        with pytest.raises(ValidationError):
            post = baker.prepare(Post, title="A" * 201, content="Content", user=user)
            post.full_clean()

    def test_post_cascade_delete(self, user, post_factory):
        """Test that post is deleted when user is deleted."""
        post = post_factory(user=user)
        post_id = post.id
        user.delete()

        with pytest.raises(Post.DoesNotExist):
            Post.objects.get(pk=post_id)
