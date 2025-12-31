"""Custom exceptions for the example app."""

from typing import Optional, Union

from django.utils.functional import Promise
from django.utils.translation import gettext_lazy as _
from rest_framework import status


class PostError(Exception):
    """Base exception for all post-related errors."""

    status_code: int = status.HTTP_400_BAD_REQUEST
    default_message: Union[str, Promise] = _("An error occurred with the post.")

    def __init__(self, message: Optional[str] = None) -> None:
        self.message = message or self.default_message
        super().__init__(self.message)


class PostNotFoundError(PostError):
    """Exception raised when a post is not found."""

    status_code = status.HTTP_404_NOT_FOUND
    default_message = _("The requested post could not be found.")


class PostUnauthorizedAccessError(PostError):
    """Exception raised when a user tries to access a post they don't have permission for."""

    status_code = status.HTTP_403_FORBIDDEN
    default_message = _("You don't have permission to access this post.")


class PostUserNotFoundError(PostError):
    """Exception raised when a user is not found in a post."""

    status_code = status.HTTP_404_NOT_FOUND
    default_message = _("The requested user is not in the post.")
