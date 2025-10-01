from rest_framework import viewsets
from .models import Pet, ServiceAction, FoodProduct, PetFood, Accessory
from .serializers import (
    PetSerializer,
    ServiceActionSerializer,
    FoodProductSerializer,
    PetFoodSerializer,
    AccessorySerializer
)

class PetViewSet(viewsets.ModelViewSet):
    queryset = Pet.objects.all().order_by('-created_at')
    serializer_class = PetSerializer

class ServiceActionViewSet(viewsets.ModelViewSet):
    queryset = ServiceAction.objects.all().order_by('-created_at')
    serializer_class = ServiceActionSerializer

class FoodProductViewSet(viewsets.ModelViewSet):
    queryset = FoodProduct.objects.all().order_by('-id')  # último producto agregado primero
    serializer_class = FoodProductSerializer

class PetFoodViewSet(viewsets.ModelViewSet):
    queryset = PetFood.objects.all().order_by('-date')  # historial más reciente primero
    serializer_class = PetFoodSerializer

class AccessoryViewSet(viewsets.ModelViewSet):
    queryset = Accessory.objects.all().order_by('-id')
    serializer_class = AccessorySerializer
