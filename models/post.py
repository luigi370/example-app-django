"""
Post models.
"""

from django.db import models
from django.utils.translation import gettext_lazy as _

from user.models import User


class Post(models.Model):
    title = models.CharField(
        max_length=200,
        blank=False,
        help_text=_("The title of the post"),
    )
    content = models.TextField(
        blank=False,
        help_text=_("The content of the post"),
    )
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        help_text=_("The user who created this post"),
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        help_text=_("The date and time when the post was created"),
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        help_text=_("The date and time when the post was last updated"),
    )

    def __str__(self) -> str:
        return self.title
