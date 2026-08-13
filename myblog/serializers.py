from rest_framework import serializers
from .models import Post

class PostSerializer(serializers.ModelSerializer):
    """
    Used for returning posts to the client.
    """
    class Meta:
        model = Post
        fields = [
            "id",
            "title",
            "content",
            "author",
            "created_at",
            "updated_at",
        ]
        read_only_fields = fields

class CreatePostSerializer(serializers.ModelSerializer):
    """
    Used when creating a post.
    """

    class Meta:
        model = Post
        fields = [
            "title",
            "content",
        ]

class UpdatePostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = [
            "title",
            "content",
        ]

