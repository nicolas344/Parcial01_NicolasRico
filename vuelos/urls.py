from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('registrar/', views.register_vuelo, name='registro_vuelo'),
    path('listar/', views.listar_vuelos, name='listar_vuelos'),
    path('estadisticas/', views.estadisitcas_vuelos, name='vuelo_estadisticas'),
]
