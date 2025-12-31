"""Repository layer for post data access."""

from typing import Any, Dict

from django.db.models import QuerySet

from example.models.post import Post
from user.models import User


class PostRepository:
    """Repository for handling post data access."""

    def get_posts_for_user(self, user_id: int) -> QuerySet[Post]:
        """Get all posts for a specific user."""
        return Post.objects.filter(user_id=user_id).order_by("-created_at")

    def get_post_by_id(self, post_id: int) -> Post:
        """Get a specific post by ID."""
        return Post.objects.get(pk=post_id)

    def get_post_by_id_with_related(self, post_id: int) -> Post:
        """Get a specific post by ID with related objects."""
        return Post.objects.select_related("user").get(pk=post_id)

    def create_post(self, post_data: Dict[str, Any]) -> Post:
        """Create a new post."""
        post = Post(**post_data)
        post.save()
        return post

    def update_post(self, post: Post, post_data: Dict[str, Any]) -> Post:
        """Update an existing post."""
        for key, value in post_data.items():
            setattr(
                post,
                f"{key}_id" if key == "user" else key,
                value,
            )
        post.save()
        return post

    def delete_post(self, post: Post) -> bool:
        """Delete a post."""
        post.delete()
        return True

    def check_owner(self, user: User, post: Post) -> bool:
        """Check if a user is the owner of a post."""
        return user.id == post.user_id
