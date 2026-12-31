from django.shortcuts import render
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.contrib.auth.models import User
from rest_framework import status
from rest_framework.permissions import IsAdminUser
from .serializers import UserRegistrationSerializer, UserListSerializer
from services.external_api import fetch_external_users
from drf_spectacular.utils import extend_schema, OpenApiResponse
from rest_framework import generics, filters
from django_filters.rest_framework import DjangoFilterBackend

@extend_schema(
    summary="Get user profile",
    description="Returns the profile details of the currently authenticated user. Requires a valid JWT access token.",
    responses={
        200: OpenApiResponse(description="User profile retrieved successfully."),
        401: OpenApiResponse(description="Authentication credentials were not provided or are invalid."),
    },
)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def profile(request, version=None):
    user = request.user

    if request.version == 'v2':
        data = {
            'user': {
                'id': user.id,
                'name': user.username,
                'email_address': user.email,
            },
            'account_status': 'active' if user.is_active else 'inactive',
        }
    else:
        data = {
            'id': user.id,
            'username': user.username,
            'email': user.email,
            'is_staff': user.is_staff,
            'is_superuser': user.is_superuser,
        }

    return Response(data)





@extend_schema(
    summary="Register a new user",
    description=(
        "Creates a new user account using username, email, and password. "
        "The password is write-only and is securely hashed before storage."
    ),
    request=UserRegistrationSerializer,
    responses={
        201: OpenApiResponse(
            description="User registered successfully."
        ),
        400: OpenApiResponse(
            description="Invalid registration data."
        ),
    },
)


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
@extend_schema(
    summary="Admin dashboard",
    description="Allows only authenticated admin users to access the admin dashboard.",
    responses={
        200: OpenApiResponse(description="Admin dashboard access granted."),
        403: OpenApiResponse(description="Permission denied. Admin access required."),
    },
)

@api_view(['GET'])
@permission_classes([IsAdminUser])
def admin_dashboard(request):
    return Response({
        'message': 'Welcome Admin! You have access to this endpoint.'
    })

@extend_schema(
    summary="Fetch external users",
    description="Fetches user data from the external JSONPlaceholder API. Requires a valid JWT access token.",
    responses={
        200: OpenApiResponse(description="External users retrieved successfully."),
        401: OpenApiResponse(description="Authentication credentials are missing or invalid."),
        503: OpenApiResponse(description="External API is unavailable or returned an unexpected response."),
    },
)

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

class AllUsersView(generics.ListAPIView):
    queryset = User.objects.all().order_by('id')
    serializer_class = UserListSerializer
    permission_classes = [IsAdminUser]

    filter_backends = [
    filters.SearchFilter,
    filters.OrderingFilter,
    DjangoFilterBackend,
]

    filterset_fields = ['is_staff', 'is_superuser']

    search_fields = ['username', 'email']

    ordering_fields = [
        'id',
        'username',
        'email',
        'is_staff',
    ]

    ordering = ['id']