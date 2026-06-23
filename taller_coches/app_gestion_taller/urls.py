from django.urls import path
from .views import lista_clientes, detalle_cliente, registrar_cliente, registrar_coche, registrar_servicio, buscar_nomcliente, buscar_coche_por_matricula, buscar_marca_modelo_por_cliente, buscar_servicios_por_fecha, buscar_servicio_por_coche, nuevo_cliente, lista_coches, nuevo_coche, lista_servicios, nuevo_servicio


urlpatterns = [
    path('clientes/', lista_clientes, name="lista_cliente"),
    path('clientes/<int:cliente_id>/', detalle_cliente, name='detalle_cliente'),
    path('coches/', lista_coches, name="lista_coche"),
    path('servicios/', lista_servicios, name="lista_servicio"),

    path('clientes/registrar/', registrar_cliente, name='registrar_cliente'),
    path('coches/registrar/', registrar_coche, name='registrar_coche'),
    path('servicios/registrar/', registrar_servicio, name="registrar_servicio"),

    path('clientes/<int:cliente_id>/', buscar_nomcliente, name="buscar_nomcliente"),
    path('coches/<str:matricula>/', buscar_coche_por_matricula, name="buscar_coche_por_matricula"),
    path('coches/<int:cliente_id>/', buscar_marca_modelo_por_cliente, name="buscar_marca_modelo_por_cliente"),
    path('servicios/<date:fecha>/', buscar_servicios_por_fecha, name="buscar_servicios_por_fecha"),
    path('coches/<int:coche_id>/servicios', buscar_servicio_por_coche, name="buscar_servicio_por_coche"),

    path('clientes/nuevo/', nuevo_cliente, name="nuevo_cliente"),
    path('coches/nuevo/', nuevo_coche, name="nuevo_coche"),
    path('servicios/nuevo/', nuevo_servicio, name="nuevo_servicio")
]