import json
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt
from .services import create_user, authenticate_user
from .jwt_utils import generate_token

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

@csrf_exempt
@require_POST
def register(request):
    try:
        data = json.loads(request.body)
        user = create_user(data)

        return JsonResponse(
            {
                "message": "user created successfully",
                "user_id": user.id,
            },
            status=201,
        )

    except ValueError as e:
        return JsonResponse(
            {"error": str(e)},
            status=400,
        )

    except (json.JSONDecodeError, KeyError):
        return JsonResponse(
            {"error":"Invalid request data."},
            status=400,
        )

@csrf_exempt
@api_view(["POST"])
def login(request):

    try:
        username = request.data["username"]
        password = request.data["password"]

        user = authenticate_user(username, password)

        token = generate_token(user)    

        response = Response(
            {
                "access_token":token,
                "user": {
                    "id" :user.id,
                    "username": user.username
                }
            },
            status=status.HTTP_200_OK
        )

        response.set_cookie(
            key="access_token",
            value=token,
            httponly=True,
            samesite="Lax",
            secure=True,
        )

        return response

    except ValueError as e:
        return Response({
            "error": str(e)
        },
        status= status.HTTP_401_UNAUTHORIZED
        )


@api_view(["POST"])
def logout(request):
    response = Response(
        {"message": "Logged out successfully"},
        status=status.HTTP_200_OK
    )

    response.delete_cookie("access_token")

    return response