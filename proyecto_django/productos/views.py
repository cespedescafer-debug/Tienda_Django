from django.shortcuts import render
from .forms import ContactoTiendaForm, RegistroClienteForm
from .models import Categoria, Producto
from .services import registrar_contacto_tienda

# Create your views here.
def lista_productos(request): #Paso 2
   #productos= [
   #   {'nombre': 'Camisa', 'precio':20, 'en_oferta': True},
   #    {'nombre': 'Pantalon', 'precio':10, 'en_oferta': False},
   #    {'nombre': 'Blusa', 'precio':70, 'en_oferta': True},
   #    {'nombre': 'Zapatos', 'precio':100, 'en_oferta': False},
   #]
    categoria_id = request.GET.get("categoria")
    categorias = Categoria.objects.all()
    productos = Producto.objects.select_related("categoria").order_by("nombre")

    if categoria_id:
        productos = productos.filter(categoria_id=categoria_id)
    
    return render(
        request,
        "productos/lista_productos.html",
        {
            "productos": productos,
            "categorias": categorias,
            "categoria_seleccionada": categoria_id,
        },
    )

def contacto_tienda(request):
    enviado = False
    datos_enviados = None

    if request.method == 'POST':
        form = ContactoTiendaForm(request.POST)
        if form.is_valid():
            datos = form.cleaned_data
            registrar_contacto_tienda(datos)
            datos_enviados = datos
            enviado = True
            form = ContactoTiendaForm()
    else:
        form = ContactoTiendaForm()
    
    return render (
        request,
        'productos/contacto.html',
        {
            'form': form,
            'enviado': enviado,
            'datos_enviados': datos_enviados,
        }
    )

# Formulario de Registro de Cliente con Validaciones Avanzadas (Lab 6)
def registro_cliente(request):
    enviado = False
    cliente_registrado = None

    if request.method == "POST":
        form = RegistroClienteForm(request.POST)
        if form.is_valid():
            cliente_registrado = form.cleaned_data
            enviado = True
            form = RegistroClienteForm()  # Reset
    else:
        form = RegistroClienteForm()

    return render(
        request,
        "productos/registro_cliente.html",
        {
            "form": form,
            "enviado": enviado,
            "cliente_registrado": cliente_registrado,
        },
    )

# Dashboard Central (Página de Inicio del Sitio)
def dashboard(request):
    resumen = {
        "total_productos": Producto.objects.count(),
        "en_oferta": Producto.objects.filter(en_oferta=True).count(),
        "categorias": Categoria.objects.count(),
        "sucursales": 0,
    }
    return render(request, "productos/dashboard.html", {"resumen": resumen})
