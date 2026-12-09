from django.db import models
from django.conf import settings

class Producto(models.Model):
    nombre = models.CharField(max_length=150)
    categoria = models.CharField(max_length=100)
    precio = models.IntegerField()
    stock = models.IntegerField()
    imagen = models.URLField(max_length=500, blank=True, null=True)

    def __str__(self):
        return f"{self.nombre} - ${self.precio}"


class CambioCatalogo(models.Model):
    class Accion(models.TextChoices):
        CREAR = 'crear', 'Creación'
        EDITAR = 'editar', 'Edición'
        ELIMINAR = 'eliminar', 'Eliminación'
        VENTA = 'venta', 'Ajuste de stock por venta'

    producto = models.ForeignKey(
        Producto,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='cambios_catalogo',
    )
    nombre_producto = models.CharField(max_length=150)
    accion = models.CharField(max_length=12, choices=Accion.choices)
    detalles = models.JSONField(default=list)
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='cambios_catalogo',
    )
    usuario_nombre = models.CharField(max_length=150)
    fecha = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-fecha', '-id']
        verbose_name = 'cambio del catálogo'
        verbose_name_plural = 'cambios del catálogo'

    def __str__(self):
        return f'{self.get_accion_display()} · {self.nombre_producto}'


class Pedido(models.Model):
    class Estado(models.TextChoices):
        EN_PREPARACION = 'en_preparacion', 'En preparación'

    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='pedidos',
    )
    creado = models.DateTimeField(auto_now_add=True)
    estado = models.CharField(
        max_length=24,
        choices=Estado.choices,
        default=Estado.EN_PREPARACION,
    )
    total = models.PositiveIntegerField()

    class Meta:
        ordering = ['-creado', '-id']

    def __str__(self):
        return f'Pedido #{self.id} - {self.usuario}'


class ItemPedido(models.Model):
    pedido = models.ForeignKey(
        Pedido,
        on_delete=models.CASCADE,
        related_name='items',
    )
    producto = models.ForeignKey(
        Producto,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='items_pedido',
    )
    nombre_producto = models.CharField(max_length=150)
    precio_unitario = models.PositiveIntegerField()
    cantidad = models.PositiveIntegerField()

    @property
    def subtotal(self):
        return self.precio_unitario * self.cantidad

    def __str__(self):
        return f'{self.nombre_producto} x {self.cantidad}'


class ConsultaCliente(models.Model):
    nombre = models.CharField(max_length=100)
    correo = models.EmailField()
    mensaje = models.TextField()
    producto_interes = models.ForeignKey(
        'Producto',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )
    fecha = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Consulta de {self.nombre} ({self.correo})'


class ComentarioProducto(models.Model):
    producto = models.ForeignKey(
        Producto,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='comentarios',
    )
    nombre = models.CharField(max_length=100)
    comentario = models.TextField(max_length=1000)
    fecha = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-fecha', '-id']
        verbose_name = 'comentario de producto'
        verbose_name_plural = 'comentarios de productos'

    def __str__(self):
        return f'Comentario de {self.nombre} sobre {self.producto.nombre}'
