from django.contrib import admin
from .models import Cliente, Pedido, Producto


@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('nombre_cliente','email','telefono','tipo_entrenador','puntos_lealtad')

# Registrar pero no es obligatorio mostrar todos
admin.site.register(Pedido)
admin.site.register(Producto)