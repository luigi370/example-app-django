"""Service layer for post operations."""

from typing import Any

from example.api.v1.dtos import CreatePostDto, PostResponseDto, UpdatePostDto
from example.exceptions import PostNotFoundError, PostUnauthorizedAccessError
from example.repositories import PostRepository
from user.models import User


class PostService:
    """Service for handling post operations."""

    def __init__(self, post_repository: PostRepository):
        self.post_repository = post_repository

    def get_posts_for_user(self, user_id: int) -> list[PostResponseDto]:
        """Get all posts for a specific user."""
        posts = self.post_repository.get_posts_for_user(user_id)
        return [PostResponseDto.model_validate(post) for post in posts]

    def get_post_by_id(self, post_id: int, user: User) -> PostResponseDto:
        """Get a specific post by ID."""
        try:
            post = self.post_repository.get_post_by_id_with_related(post_id)

        except Exception as e:
            raise PostNotFoundError() from e

        if not self.post_repository.check_owner(user, post):
            raise PostUnauthorizedAccessError()

        return PostResponseDto.model_validate(post)

    def create_post(self, post_data: CreatePostDto, user_id: int) -> PostResponseDto:
        """Create a new post."""
        post_dict = post_data.model_dump()
        post_dict["user_id"] = user_id
        post = self.post_repository.create_post(post_dict)
        return PostResponseDto.model_validate(
            self.post_repository.get_post_by_id_with_related(post.id)
        )

    def update_post(
        self, post_id: int, post_data: UpdatePostDto, user: Any
    ) -> PostResponseDto:
        """Update an existing post."""
        post_dict = post_data.model_dump(exclude_unset=True)

        try:
            post = self.post_repository.get_post_by_id(post_id)
        except Exception as e:
            raise PostNotFoundError() from e

        if not self.post_repository.check_owner(user, post):
            raise PostUnauthorizedAccessError()

        updated_post = self.post_repository.update_post(post, post_dict)
        return PostResponseDto.model_validate(updated_post)

    def delete_post(self, post_id: int, user: Any) -> bool:
        """Delete a post."""
        try:
            post = self.post_repository.get_post_by_id(post_id)
        except Exception as e:
            raise PostNotFoundError() from e

        if not self.post_repository.check_owner(user, post):
            raise PostUnauthorizedAccessError()

        return self.post_repository.delete_post(post)
