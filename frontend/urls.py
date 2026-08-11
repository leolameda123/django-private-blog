from django.urls import path
from .views import *

urlpatterns = [
    path("", login_page, name="login_page"),
    path("blog/", posts_page,name="posts_page"),
]