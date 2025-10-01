from rest_framework import serializers
from .models import Pet, ServiceAction, FoodProduct, PetFood, Accessory

class ServiceActionSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceAction
        fields = '__all__'

class PetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pet
        fields = '__all__'

class FoodProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = FoodProduct
        fields = '__all__'

class PetFoodSerializer(serializers.ModelSerializer):
    pet_name = serializers.CharField(source="pet.name", read_only=True)
    product_name = serializers.CharField(source="product.name", read_only=True)

    class Meta:
        model = PetFood
        fields = ["id", "quantity", "date", "notes", "pet", "product", "pet_name", "product_name"]

class AccessorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Accessory
        fields = '__all__'
