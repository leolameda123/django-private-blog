from django.shortcuts import render

def login_page(request):
    return render(request, "frontend/login.html")

def posts_page(request):
    return render(
        request,
        "frontend/posts.html"
    )

def register_page(request):
    return render(
        request,
        "frontend/register.html"
    )

def create_post_page(request):
    return render(
        request,
        "frontend/create_post.html"
    )

def post_detail_page(request, post_id):
    return render(
        request,
        "frontend/post_detail.html"
    )

def update_post_page(request, post_id):
    return render(
        request,
        "frontend/update_post.html"
    )
