from django.urls import path,include


from .views import InsurancePlanViewSet,PolicyViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()

router.register(
    'plans',
    InsurancePlanViewSet,
    basename='insurance-plan'
)

router.register(
    'policies',
    PolicyViewSet,
    basename ='policy'
)

urlpatterns = [
    path('', include(router.urls)),
]