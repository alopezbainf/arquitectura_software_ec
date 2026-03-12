from django.http import JsonResponse
from .models import Cliente, Coche, Servicio, CocheServicio
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
import json

def lista_clientes( request ):
    clientes = list(Cliente.objects.values("id", "nombre", "telefono", "email"))
    return JsonResponse(clientes, safe=False)

def detalle_cliente ( request, cliente_id ):
    try:
        cliente = Cliente.objects.values("id", "nombre", "telefono", "email").get(id=cliente_id)
        return JsonResponse(cliente)
    except Cliente.DoesNotExist:
        return JsonResponse({"error": "Cliente no encontrado"}, status=404)
    
@csrf_exempt
def registrar_cliente(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            cliente = Cliente.objects.create(
                nombre = data['nombre'],
                telefono = data['telefono'],
                email = data['email']
            )
            return JsonResponse({"mensaje": "Cliente registrado con éxito", "cliente_id": cliente.id})
        except KeyError:
            return JsonResponse({"error": "Datos incompletos"}, status = 400)
    return JsonResponse({"error": "Método no permitido"}, status = 405)

@csrf_exempt
def registrar_coche(request):
    if request.method == 'POST':
        try: 
            data = json.loads(request.body)
            cliente = Cliente.objects.get(id=data['cliente_id'])
            coche = Coche.objects.create(
                cliente = cliente,
                marca = data['marca'],
                modelo = data['modelo'],
                matricula = data['matricula']
            )
            return JsonResponse({"mensaje": "Coche registrado con éxito", "coche_id": coche.id})
        except Cliente.DoesNotExist:
            return JsonResponse({"error": "Cliente no encontrado"}, status = 404)
        except KeyError:
            return JsonResponse({"error": "Datos incompletos"}, status = 400)
    return JsonResponse({"error": "Método no permitido"}, status = 405)

@csrf_exempt
def registrar_servicio(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            coche = Coche.objects.get(id=data['coche_id'])
            servicio = Servicio.objects.create(
                nombre = data['nombre'],
                descripcion = data['descripcion']
            )
            CocheServicio.objects.create(coche=coche, servicio=servicio)
            return JsonResponse({"mensaje": "Servicio registrado con éxito", "servicio_id": servicio.id})
        except Coche.DoesNotExist:
            return JsonResponse({"error": "Coche no encontrado"}, status = 404)
        except KeyError: 
            return JsonResponse({"error": "Datos incompletos"}, status = 400)
    return JsonResponse({"error": "Método no permitido"}, status = 405)

@csrf_exempt
def buscar_nomcliente(request, cliente_id):
    try:
        cliente = Cliente.objects.values("id", "nombre").get(id=cliente_id)
        return JsonResponse(cliente)
    except Cliente.DoesNotExist:
        return JsonResponse({"error": "Cliente no encontrado"}, status = 404)

##@csrf_exempt
##def buscar_coche_por_cliente(request, cliente_id):
##    try:
##        coche = Coche.objects.values("id", "marca", "modelo", "matricula").get(cliente=cliente_id)
##        return JsonResponse(coche)
##    except Cliente.DoesNotExist:
##        return JsonResponse({"error": "Cliente no encontrado"})

@csrf_exempt
def buscar_coche_por_matricula(request, matricula):
    try:
        coche = Coche.objects.values("id","marca", "modelo", "matricula").get(matricula=matricula)
        return JsonResponse(coche)
    except Coche.DoesNotExist:
        return JsonResponse({"error": "Coche no encontrado"}, status=404)

@csrf_exempt
def buscar_marca_modelo_por_cliente(request, cliente_id):
    try:
        coches = list(Coche.objects.filter(cliente_id=cliente_id).values("id", "marca", "modelo"))
        return JsonResponse(coches)
    except Cliente.DoesNotExist:
        return JsonResponse({"error": "Cliente no encontrado"}, status = 404)

@csrf_exempt
def buscar_servicios_por_fecha(request, fecha):
    try:
        servicios = list(CocheServicio.objects.filter(fecha=fecha).select_related('servicio').values("servicio_id", "servicio_nombre", "servicio_descripcion"))
        return JsonResponse(servicios)
    except CocheServicio.DoesNotExist:
        return JsonResponse({"error": "No existen servicios en esa fecha"}, status = 404)
    except:
        return JsonResponse({"error": "Formato de fecha no válido"})
    
@csrf_exempt
def buscar_servicio_por_coche(request, cliente_id):
    try:
        coche = Coche.objects.get(id=cliente_id)
        servicios = list(CocheServicio.objects.filter(coche=coche).values("coche", "servicio", "fecha"))
        return JsonResponse(servicios)
    except Coche.DoesNotExist:
        return JsonResponse({"error": "Coche no encontrado"}, status=404)
