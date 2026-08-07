from functools import wraps

from rest_framework.response import Response
from rest_framework import status

from .services import get_post_by_id

def author_required(view_func):

    @wraps(view_func)
    def wrapper(request, *args, **kwargs):

        post_id = kwargs.get("post_id")
        try:
            post = get_post_by_id(post_id)

        except ValueError as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_404_NOT_FOUND
            )
    
        if post.author != request.user:
            return Response(
                {"error": "Forbidden"},
                status=status.HTTP_403_FORBIDDEN
            )

        request.post = post

        return view_func(request, *args, **kwargs)

    return wrapper