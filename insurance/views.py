from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from rest_framework.permissions import AllowAny,IsAuthenticated

from .models import InsurancePlan, Policy
from .serializers import InsurancePlanSerializer, PolicySerializer
from .permissions import IsAdminOrReadOnly

class InsurancePlanViewSet(viewsets.ModelViewSet):
    queryset = InsurancePlan.objects.all()
    serializer_class = InsurancePlanSerializer
    permission_classes = [IsAdminOrReadOnly]


class PolicyViewSet(viewsets.ModelViewSet):
    serializer_class = PolicySerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Policy.objects.filter(user = self.request.user)

    def perform_create(self,serializer):
        serializer.save(user = self.request.user)