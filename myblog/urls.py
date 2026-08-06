from django.urls import path
from .views import create_post_view, get_posts

urlpatterns = [
    path("", get_posts, name="posts"),
    path("create/", create_post_view, name="create-post"),
]