from django.urls import path, include
from . import views

urlpatterns = [
    path("blogposts/", views.BlogPostListCreate.as_view(), name="blog-post-list-create-view"),
    path(
        "blogposts/<int:pk>",
        views.BlogPostRetrieveUpdateDestroy.as_view(),
        name="blog-post-retrieve-update-destroy-view"
    ),
    path("blogposts/list", views.BlogPostList.as_view(), name="list")]
