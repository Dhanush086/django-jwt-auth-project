from django.urls import path
from .views import external_users

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from .views import profile, register, admin_dashboard, AllUsersView, external_users
urlpatterns = [
    path('login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('profile/', profile, name='profile'),
    path('register/', register, name='register'),
    path('admin-dashboard/', admin_dashboard, name='admin_dashboard'),
    path('external-users/', external_users, name='external_users'),
    path('users/', AllUsersView.as_view(), name='all_users'),
]