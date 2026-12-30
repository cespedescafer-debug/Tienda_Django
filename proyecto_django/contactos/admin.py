from django.contrib import admin
from .models import Contacto

# Register your models here.
@admin.register(Contacto)
class ContactoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'correo', 'telefono', 'asunto', 'creado_en')
    search_fields = ('nombre', 'correo', 'asunto')
