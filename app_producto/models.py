# app_producto/models.py

from django.db import models

class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    TIPO_CHOICES = [
        ('Varita', 'Varita'),
        ('Pocion', 'Pocion'),
        ('Libro', 'Libro'),
        ('Amuleto', 'Amuleto'),
        ('Ingrediente', 'Ingrediente'),
        ('Otro', 'Otro'),
    ]
    tipo_producto = models.CharField(max_length=20, choices=TIPO_CHOICES, default='Otro')
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField(default=0)
    descripcion = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nombre