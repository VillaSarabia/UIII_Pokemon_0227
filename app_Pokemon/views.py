from django.shortcuts import render, redirect, get_object_or_404
from .models import Cliente

# 1. Página de inicio del sistema
def inicio_Pokemon(request):
    return render(request, 'inicio.html')

# 2. Agregar cliente (muestra formulario y procesa envío)
def agregar_cliente(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre_cliente')
        email = request.POST.get('email')
        direccion = request.POST.get('direccion')
        telefono = request.POST.get('telefono')
        tipo_entrenador = request.POST.get('tipo_entrenador')
        puntos = request.POST.get('puntos_lealtad') or 0

        Cliente.objects.create(
            nombre_cliente=nombre,
            email=email,
            direccion=direccion,
            telefono=telefono,
            puntos_lealtad=int(puntos),
            tipo_entrenador=tipo_entrenador
        )
        return redirect('ver_cliente')
    return render(request, 'clientes/agregar_cliente.html')

# 3. Ver clientes (listado)
def ver_cliente(request):
    clientes = Cliente.objects.all().order_by('nombre_cliente')
    return render(request, 'clientes/ver_cliente.html', {'clientes': clientes})

# 4. Mostrar formulario de actualización (editar)
def actualizar_cliente(request, cliente_id):
    cliente = get_object_or_404(Cliente, pk=cliente_id)
    return render(request, 'clientes/actualizar_cliente.html', {'cliente': cliente})

# 5. Procesar actualización (submit)
def realizar_actualizacion_cliente(request, cliente_id):
    cliente = get_object_or_404(Cliente, pk=cliente_id)
    if request.method == 'POST':
        cliente.nombre_cliente = request.POST.get('nombre_cliente')
        cliente.email = request.POST.get('email')
        cliente.direccion = request.POST.get('direccion')
        cliente.telefono = request.POST.get('telefono')
        cliente.tipo_entrenador = request.POST.get('tipo_entrenador')
        cliente.puntos_lealtad = int(request.POST.get('puntos_lealtad') or 0)
        cliente.save()
        return redirect('ver_cliente')
    return redirect('actualizar_cliente', cliente_id=cliente_id)

# 6. Borrar cliente (confirmación y borrado)
def borrar_cliente(request, cliente_id):
    cliente = get_object_or_404(Cliente, pk=cliente_id)
    if request.method == 'POST':
        cliente.delete()
        return redirect('ver_cliente')
    return render(request, 'clientes/borrar_cliente.html', {'cliente': cliente})