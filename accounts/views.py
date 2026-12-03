from django.shortcuts import render

# Create your views here.
from rest_framework import generics
from rest_framework.permissions import AllowAny
from .serializers import ResgisterSerializer


class RegisterView(generics.CreateAPIView):
    serializer_class=ResgisterSerializer
    permission_classes=[AllowAny]