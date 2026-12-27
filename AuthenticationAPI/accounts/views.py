from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from django.contrib.auth import authenticate, login, logout
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny
from django.views.decorators.csrf import ensure_csrf_cookie
from django.utils.decorators import method_decorator



class ProfileView(APIView):

    def get(self, request):
        return Response({
            "username": request.user.username,
            "email": request.user.email,
            "authenticated": request.user.is_authenticated
        })

class LoginView(APIView):

    permission_classes = [AllowAny]

    def post(self, request):

        username = request.data.get('username')
        password = request.data.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)

            return Response({
                "message": "Login successful",
                "username": user.username
            })

        return Response(
            {"error": "Invalid credentials"},
            status=status.HTTP_400_BAD_REQUEST
        )

class LogoutView(APIView):

    def post(self, request):
        logout(request)

        return Response({
            "message": "Logout successful"
        })

@method_decorator(ensure_csrf_cookie, name='dispatch')
class CSRFCookieView(APIView):

    permission_classes = [AllowAny]

    def get(self, request):
        return Response({
            "message": "CSRF cookie set"
        })