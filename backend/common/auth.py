
from django.contrib.auth import authenticate


def authenticate_user(request, username, password):
    return authenticate(
        request,
        username=username,
        password=password
    )
