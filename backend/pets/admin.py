from django.contrib import admin
from .models import Pet, ServiceAction, FoodProduct, PetFood, Accessory

@admin.register(Pet)
class PetAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'species', 'age', 'price', 'available', 'created_at')
    list_filter = ('species', 'available')
    search_fields = ('name', 'species')


@admin.register(ServiceAction)
class ServiceActionAdmin(admin.ModelAdmin):
    list_display = ('id', 'pet', 'action_type', 'scheduled_at', 'completed', 'created_at')
    list_filter = ('completed', 'scheduled_at', 'created_at')
    search_fields = ('action_type', 'pet__name')


@admin.register(FoodProduct)
class FoodProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'brand', 'price', 'stock', 'for_species')
    list_filter = ('brand', 'for_species')
    search_fields = ('name', 'brand')


@admin.register(PetFood)
class PetFoodAdmin(admin.ModelAdmin):
    list_display = ('id', 'pet', 'product', 'quantity', 'date', 'notes')
    list_filter = ('date', 'product')
    search_fields = ('pet__name', 'product__name')


@admin.register(Accessory)
class AccessoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'price', 'stock')
    list_filter = ('price',)
    search_fields = ('name',)
