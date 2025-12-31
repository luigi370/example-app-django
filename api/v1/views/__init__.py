"""Views package for example app API v1."""

from example.api.v1.views.post_views import (
    PostCreateView,
    PostDeleteView,
    PostListView,
    PostRetrieveView,
    PostUpdateView,
)

__all__ = [
    "PostListView",
    "PostCreateView",
    "PostRetrieveView",
    "PostUpdateView",
    "PostDeleteView",
]
