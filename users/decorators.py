from functools import wraps
from .jwt_utils import decode_token
from .models import User
from .services import get_user_by_id

from django.shortcuts import redirect

from rest_framework.response import Response
from rest_framework import status

def jwt_required(view_function):
    @wraps(view_function)
    def wrapper(request, *args, **kwargs):

        auth_header = request.headers.get("Authorization")

        if not auth_header:
            return Response(
                {"error": "Authorization header missing"},
                status=status.HTTP_401_UNAUTHORIZED
            )

        parts = auth_header.split()

        if len(parts) != 2 or parts[0] != "Bearer":
            return Response(
                {"error": "Invalid Autorization header"},
                status=status.HTTP_401_UNAUTHORIZED
            )

        token = parts[1]

        try:
            payload = decode_token(token)
        except ValueError as e:
            return Response(
                {"error":str(e)},
                status=status.HTTP_401_UNAUTHORIZED
            )
        
        try:
            user = get_user_by_id(payload["user_id"])            
        except ValueError as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_401_UNAUTHORIZED
            )

        request.user = user

        return view_function(request, *args, **kwargs)

    return wrapper


def jwt_page_required(view_func):

    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        token = request.COOKIES.get("access_token")

        if not token:
            return redirect("/")

        try:
            payload = decode_token(token)

        except ValueError:
            return redirect("/")

        request.user_id = payload["user_id"]

        return view_func(request, *args, **kwargs)

    return wrapper