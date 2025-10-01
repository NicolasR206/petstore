from django.db import models
from django.contrib.auth import get_user_model
from django.utils import timezone

class Pet(models.Model):
    SPECIES_CHOICES = [
        ('dog','Perro'),
        ('cat','Gato'),
        ('bird','Ave'),
        ('other','Otro'),
    ]
    name = models.CharField(max_length=120)
    species = models.CharField(max_length=100, blank=True, null=True)
    age = models.PositiveIntegerField()
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    available = models.BooleanField(default=True)
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self): return f"{self.name} ({self.species})"

class ServiceAction(models.Model):
    """Acciones/servicios que se asignan a una mascota"""
    pet = models.ForeignKey(Pet, on_delete=models.CASCADE, related_name='actions')
    action_type = models.CharField(max_length=100)  # e.g. 'Baño', 'Corte'
    notes = models.TextField(blank=True)
    scheduled_at = models.DateTimeField(null=True, blank=True)
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self): return f"{self.action_type} -> {self.pet.name}"

class FoodProduct(models.Model):
    name = models.CharField(max_length=150)
    brand = models.CharField(max_length=120, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField(default=0)
    for_species = models.CharField(max_length=50, blank=True)  # optional tag

    def __str__(self): return self.name

class PetFood(models.Model):
    """Registro de alimentación de una mascota (lo que se le da en la tienda)"""
    pet = models.ForeignKey(Pet, on_delete=models.CASCADE, related_name='feedings')
    product = models.ForeignKey(FoodProduct, on_delete=models.SET_NULL, null=True)
    quantity = models.PositiveIntegerField(default=1)
    date = models.DateTimeField(auto_now_add=True)
    notes = models.TextField(blank=True)

    def __str__(self): return f"{self.pet.name} - {self.product.name if self.product else 'Producto eliminado'}"

class Accessory(models.Model):
    name = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField(default=0)

    def __str__(self): return self.name
