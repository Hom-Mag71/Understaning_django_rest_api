from knox.views import LoginView
from rest_framework.authentication import BasicAuthentication
from rest_framework.permissions import AllowAny


class CustomLoginView(LoginView):

    authentication_classes = [BasicAuthentication]
    permission_classes = [AllowAny]
    throttle_scope = 'login'