from django.shortcuts import render
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.contrib.auth.models import User
from rest_framework import status
from rest_framework.permissions import IsAdminUser
from .serializers import UserRegistrationSerializer
from services.external_api import fetch_external_users


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def profile(request):
    user = request.user

    data = {
        'id': user.id,
        'username': user.username,
        'email': user.email,
        'is_staff': user.is_staff,
        'is_superuser': user.is_superuser,
    }

    return Response(data)

# Create your views here.
@api_view(['POST'])
def register(request):
    serializer = UserRegistrationSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(
            {'message': 'User registered successfully'},
            status=status.HTTP_201_CREATED
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )

@api_view(['GET'])
@permission_classes([IsAdminUser])
def admin_dashboard(request):
    return Response({
        'message': 'Welcome Admin! You have access to this endpoint.'
    })

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def external_users(request):
    users = fetch_external_users()

    if users is None:
        return Response(
            {'error': 'Unable to fetch external users'},
            status=status.HTTP_503_SERVICE_UNAVAILABLE
        )

    return Response(users, status=status.HTTP_200_OK)