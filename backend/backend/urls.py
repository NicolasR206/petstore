# backend/urls.py
from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from pets.views import PetViewSet, ServiceActionViewSet, FoodProductViewSet, PetFoodViewSet, AccessoryViewSet

router = routers.DefaultRouter()
router.register(r'pets', PetViewSet)
router.register(r'service-actions', ServiceActionViewSet)
router.register(r'food-products', FoodProductViewSet)
router.register(r'pet-foods', PetFoodViewSet)
router.register(r'accessories', AccessoryViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),   # <- IMPORTANTE
]
