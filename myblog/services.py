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

def get_post_by_id(post_id):
    try:
        return Post.objects.get(id=post_id)
    except Post.DoesNotExist:
        raise ValueError("Post not found")

def update_post(post, data):

    post.title = data["title"]
    post.content = data["content"]

    post.save()

    return post

def delete_post(post):
    post.delete()
