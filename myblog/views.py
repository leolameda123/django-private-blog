from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from users.decorators import jwt_required

from .serializers import PostSerializer
from .services import create_post, get_all_posts

@api_view(["POST"])
@jwt_required
def create_post_view(request):

    serializer = PostSerializer(data=request.data)

    if not serializer.is_valid():
        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    post = create_post(
        serializer.validated_data,
        request.user
    )

    return Response(
        PostSerializer(post).data,
        status=status.http_201_CREATED
    )

@api_view(["GET"])
def get_posts(request):

    posts = get_all_posts()

    serializer = PostSerializer(
        posts,
        many=True
    )

    return Response(serializer.data)