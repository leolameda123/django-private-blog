from django.urls import path
from .views import *

urlpatterns = [
    path("", login_page, name="login_page"),
    path("register/", register_page, name="register_page"),
    path("blog/", posts_page,name="posts_page"),
    path("blog/create/", create_post_page, name="create_post_page"),
    path("blog/posts/<int:post_id>/", post_detail_page, name="post_detail_page"),
    path("blog/posts/<int:post_id>/update/", update_post_page, name="update_post_page")
]