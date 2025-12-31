"""URL Configuration for example app."""

from django.urls import path

from example.api.v1.views import (
    PostCreateView,
    PostDeleteView,
    PostListView,
    PostRetrieveView,
    PostUpdateView,
)

app_name = "example"

urlpatterns = [
    path("list", PostListView.as_view(), name="post-list"),
    path("create", PostCreateView.as_view(), name="post-create"),
    path("list/<int:pk>", PostRetrieveView.as_view(), name="post-retrieve"),
    path("<int:pk>/update", PostUpdateView.as_view(), name="post-update"),
    path("<int:pk>/delete", PostDeleteView.as_view(), name="post-delete"),
]
