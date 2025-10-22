# app_producto/urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_productos, name='lista_productos'),
    path('add/', views.add_producto, name='add_producto'),
    path('edit/<int:pk>/', views.edit_producto, name='edit_producto'),
    path('delete/<int:pk>/', views.delete_producto, name='delete_producto'),
]