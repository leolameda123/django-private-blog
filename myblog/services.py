from .models import Post

def create_post(data, author):

    post = Post.objects.create(
        title=data["title"],
        content=data["content"],
        author=author
    )

    return post

def get_all_posts():
    return Post.objects.all()