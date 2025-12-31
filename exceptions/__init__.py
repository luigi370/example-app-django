"""Exceptions package for example app."""

from example.exceptions.post_exceptions import (
    PostError,
    PostNotFoundError,
    PostUnauthorizedAccessError,
    PostUserNotFoundError,
)

__all__ = [
    "PostError",
    "PostNotFoundError",
    "PostUnauthorizedAccessError",
    "PostUserNotFoundError",
]
