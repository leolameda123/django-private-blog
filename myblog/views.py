from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from users.decorators import jwt_required

from .authorization import author_required

from .serializers import *
from .services import *

@api_view(["POST"])
@jwt_required
def create_post_view(request):

    serializer = CreatePostSerializer(data=request.data)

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
        status=status.HTTP_201_CREATED
    )

@api_view(["GET"])
@jwt_required
def get_posts_view(request):

    posts = get_all_posts()

    serializer = PostSerializer(
        posts,
        many=True
    )

    return Response(serializer.data)

@api_view(["GET"])
@jwt_required
def get_post_view(request, post_id):
    try:
        post = get_post_by_id(post_id)

    except ValueError as e:
        return Response(
            {"error": str(e)},
            status=status.HTTP_404_NOT_FOUND
        )

    serializer = PostSerializer(post)

    return Response(
        serializer.data,
        status=status.HTTP_200_OK
    )

@api_view(["PUT"])
@jwt_required
@author_required
def update_post_view(request, post_id):

    serializer = UpdatePostSerializer(
        data=request.data
    )

    serializer.is_valid(
        raise_exception=True
    )

    post = update_post(
        request.post,
        serializer.validated_data
    )

    response_serializer = PostSerializer(post)

    return Response(
        response_serializer.data,
        status=status.HTTP_200_OK
    )

@api_view(["DELETE"])
@jwt_required
@author_required
def delete_post_view(request, post_id):
    delete_post(request.post)

    return Response(
        status=status.HTTP_204_NO_CONTENT
    )

