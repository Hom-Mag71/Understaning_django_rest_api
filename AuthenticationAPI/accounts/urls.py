from django.urls import path
from .views import CSRFCookieView, ProfileView, LoginView, LogoutView

urlpatterns = [
    path('profile/', ProfileView.as_view()),
    path('login/', LoginView.as_view()),
    path('logout/', LogoutView.as_view()),
    path('csrf/', CSRFCookieView.as_view()),
]