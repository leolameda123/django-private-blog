from django.contrib.auth.hashers import make_password, check_password
from .models import User


def create_user(data):

    username = data["username"]
    email = data["email"]

    if User.objects.filter(username=username).exists():
        raise ValueError("Username already exists.")

    if User.objects.filter(email=email).exists():
        raise ValueError("Email already exists.")

    user = User.objects.create(

        username = username,
        email = email,
        password = make_password(data["password"]),
        first_name = data["first_name"],
        last_name=data["last_name"]
    )

    return user

def authenticate_user(username, password):
    try:
        user = User.objects.get(username=username)

    except User.DoesNotExist:
        raise ValueError("Invalid credentials")

    if not check_password(
        password,
        user.password
    ):
        raise ValueError("Invalid credentials")

    return user


def get_user_by_id(user_id):
    try:
        return User.objects.get(id=user_id)
    except User.DoesNotExist:
        raise ValueError("User not found")