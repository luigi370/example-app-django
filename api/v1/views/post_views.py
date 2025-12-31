"""API views for example app."""

from typing import Any, cast

from dependency_injector.wiring import Provide, inject
from django.db.models.query import QuerySet
from drf_spectacular.utils import extend_schema
from rest_framework import status
from rest_framework.generics import ListAPIView
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView

from core.common.mixin import UserRequirementMixin
from core.dependency_injector.containers import ApplicationContainer
from example.api.v1.dtos import CreatePostDto, PostResponseDto, UpdatePostDto
from example.exceptions.post_exceptions import (
    PostUnauthorizedAccessError,
    PostUserNotFoundError,
)
from example.services import PostService


class PostBaseView(APIView, UserRequirementMixin):
    """Base class for post views."""

    unauthorized_error = PostUnauthorizedAccessError
    user_not_found_error = PostUserNotFoundError

    @inject
    def __init__(
        self,
        post_service: PostService = Provide[ApplicationContainer.services.post_service],
        **kwargs: Any,
    ) -> None:
        super().__init__(**kwargs)
        self.post_service: PostService = post_service


class PostListView(PostBaseView, ListAPIView):
    """API endpoint for listing posts"""

    @extend_schema(
        description="Retrieve a list of all posts for the authenticated user.",
        responses={200: PostResponseDto},
    )
    def get_queryset(self) -> QuerySet[Any, Any]:
        return cast(
            QuerySet[Any, Any],
            self.post_service.get_posts_for_user(self._require_user_id(self.request)),
        )

    def list(self, request: Request, *args: Any, **kwargs: Any) -> Response:
        """Override list method to handle DTOs."""
        post_dtos = self.get_queryset()
        post_dicts = [dto.model_dump() for dto in post_dtos]

        return Response(post_dicts)


class PostCreateView(PostBaseView):
    """API endpoint for creating posts"""

    @extend_schema(
        description="Create a new post.",
        request=CreatePostDto,
        responses={201: PostResponseDto},
    )
    def post(self, request: Request, *args: Any, **kwargs: Any) -> Response:
        create_dto = CreatePostDto(**request.data)
        post_dto = self.post_service.create_post(
            create_dto, self._require_user_id(request)
        )
        return Response(post_dto.model_dump(), status=status.HTTP_201_CREATED)


class PostRetrieveView(PostBaseView):
    """API endpoint for retrieving a specific post."""

    @extend_schema(
        description="Retrieve a specific post by ID.",
        responses={200: PostResponseDto},
    )
    def get(self, request: Request, pk: int, *args: Any, **kwargs: Any) -> Response:
        user = self._require_user(request)
        post = self.post_service.get_post_by_id(pk, user)
        return Response(post.model_dump(), status=status.HTTP_200_OK)


class PostUpdateView(PostBaseView):
    """API endpoint for updating a specific post."""

    @extend_schema(
        description="Update a specific post by ID (full update).",
        request=UpdatePostDto,
        responses={200: PostResponseDto},
    )
    def put(self, request: Request, pk: int, *args: Any, **kwargs: Any) -> Response:
        update_dto = UpdatePostDto.model_validate(request.data)
        post_dto = self.post_service.update_post(pk, update_dto, request.user)
        return Response(post_dto.model_dump(), status=status.HTTP_200_OK)

    @extend_schema(
        description="Partially update a specific post by ID.",
        request=UpdatePostDto,
        responses={200: PostResponseDto},
    )
    def patch(self, request: Request, pk: int, *args: Any, **kwargs: Any) -> Response:
        update_dto = UpdatePostDto.model_validate(request.data)
        post_dto = self.post_service.update_post(pk, update_dto, request.user)
        return Response(post_dto.model_dump(), status=status.HTTP_200_OK)


class PostDeleteView(PostBaseView):
    """API endpoint for deleting specific post."""

    @extend_schema(
        description="Delete a specific post by ID.",
        responses={204: None},
    )
    def delete(self, request: Request, pk: int, *args: Any, **kwargs: Any) -> Response:
        self.post_service.delete_post(pk, request.user)
        return Response(status=status.HTTP_204_NO_CONTENT)
