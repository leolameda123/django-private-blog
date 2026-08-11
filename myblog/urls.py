from django.urls import path
from .views import *

urlpatterns = [
    path("", get_posts_view, name="posts"),
    path("create/", create_post_view, name="create_post"),
    path("posts/<int:post_id>/", get_post_view, name="get_post"),
    path("posts/<int:post_id>/update/", update_post_view, name="update_post"),
    path("posts/<int:post_id>/delete/", delete_post_view, name="delete_post"),
]