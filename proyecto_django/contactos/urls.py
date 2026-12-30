from django.urls import path
from . import views 

urlpatterns = [
    path('', views.lista_contactos, name = 'lista_contactos'),
    path('nuevo/', views.crear_contacto, name = 'crear_contacto'),
    # editar y eliminar contactos requieren un parámetro 'pk' para identificar el contacto específico
    path('editar/<int:pk>/', views.editar_contacto, name = 'editar_contacto'),
    path('eliminar/<int:pk>/', views.eliminar_contacto, name = 'eliminar_contacto'),
]
