"""Pytest fixtures for example tests."""

import pytest
from model_bakery import baker
from rest_framework.test import APIClient

from core.dependency_injector.config import ApplicationConfig
from core.dependency_injector.containers import ApplicationContainer
from example.models.post import Post
from user.models import User


@pytest.fixture
def post_service(db):
    """Create and return post service instance."""
    container = ApplicationContainer.configure(ApplicationConfig())
    container.wire(modules=[__name__])
    return container.services.post_service()


@pytest.fixture
def api_client():
    """Return API client instance."""
    return APIClient()


@pytest.fixture
def user_factory(db):
    """Factory to create users."""

    def create_user(**kwargs):
        return baker.make(User, **kwargs)

    return create_user


@pytest.fixture
def user(user_factory):
    """Create a test user."""
    return user_factory()


@pytest.fixture
def other_user(user_factory):
    """Create another test user."""
    return user_factory()


@pytest.fixture
def post_factory(db):
    """Factory to create posts."""

    def create_post(**kwargs):
        defaults = {
            "title": "Test Post",
            "content": "Test post content",
        }
        defaults.update(kwargs)
        return baker.make(Post, **defaults)

    return create_post


@pytest.fixture
def post(post_factory, user):
    """Create a test post for the main user."""
    return post_factory(user=user)


@pytest.fixture
def other_user_post(post_factory, other_user):
    """Create a post for the other user."""
    return post_factory(
        title="Other User Post",
        content="Post owned by other user",
        user=other_user,
    )


@pytest.fixture
def authenticated_client(api_client, user):
    """Return authenticated API client for the main user."""
    api_client.force_authenticate(user=user)
    return api_client
