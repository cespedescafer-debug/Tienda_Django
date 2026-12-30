from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_productos, name = 'lista_productos'),
    path('contacto/', views.contacto_tienda, name = 'contacto_tienda'),
    path("registro/", views.registro_cliente, name="registro_cliente"),
    path("dashboard/", views.dashboard, name="dashboard"),
]
