from django.urls import path
from .views import SignupView, SignInView, MeView

urlpatterns = [
    path('signup/', SignupView.as_view()),
    path('signin/', SignInView.as_view()),
    path('me/', MeView.as_view()),
]