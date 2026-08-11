from django.shortcuts import render

def login_page(request):
    return render(request, "frontend/login.html")

def posts_page(request):
    return render(
        request,
        "frontend/posts.html"
    )
