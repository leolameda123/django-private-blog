from django.shortcuts import render
from users.decorators import jwt_page_required

def login_page(request):
    return render(request, "frontend/login.html")

def register_page(request):
    return render(
        request,
        "frontend/register.html"
    )

@jwt_page_required
def posts_page(request):
    return render(
        request,
        "frontend/posts.html"
    )

@jwt_page_required
def create_post_page(request):
    return render(
        request,
        "frontend/create_post.html"
    )

@jwt_page_required
def post_detail_page(request, post_id):
    return render(
        request,
        "frontend/post_detail.html"
    )

@jwt_page_required
def update_post_page(request, post_id):
    return render(
        request,
        "frontend/update_post.html"
    )
