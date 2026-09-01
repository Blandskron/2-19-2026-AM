import json

from django.forms.models import model_to_dict
from django.shortcuts import get_object_or_404
from django.http import JsonResponse
from django.http.request import QueryDict
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_GET, require_http_methods

from productos.forms import ProductoForm
from productos.models import Producto


# =========================
# CRUD PRODUCTOS (JSON)
# =========================

def _request_data(request):
    """Convierte JSON o formularios en datos que ProductoForm pueda validar."""
    if request.content_type == 'application/json':
        data = json.loads(request.body or b'{}')
        if not isinstance(data, dict):
            raise ValueError('El cuerpo JSON debe ser un objeto.')
        return data

    if request.method in {'PUT', 'PATCH'}:
        return QueryDict(request.body)
    return request.POST


def _form_errors(form):
    return JsonResponse({'errors': form.errors.get_json_data()}, status=400)


@require_GET
def product_list_api(request):
    products = list(Producto.objects.all().values())
    return JsonResponse(products, safe=False)


@require_GET
def product_detail_api(request, pk):
    product = get_object_or_404(Producto, pk=pk)
    return JsonResponse(model_to_dict(product))


# CREATE
@csrf_exempt
@require_http_methods(["POST"])
def product_create_api(request):
    try:
        data = _request_data(request)
    except (json.JSONDecodeError, UnicodeDecodeError, ValueError) as exc:
        return JsonResponse({'error': f'JSON inválido: {exc}'}, status=400)

    form = ProductoForm(data)
    if form.is_valid():
        product = form.save()
        return JsonResponse(model_to_dict(product), status=201)
    return _form_errors(form)


# UPDATE
@csrf_exempt
@require_http_methods(["PUT", "PATCH", "POST"])
def product_update_api(request, pk):
    product = get_object_or_404(Producto, pk=pk)
    try:
        data = _request_data(request)
    except (json.JSONDecodeError, UnicodeDecodeError, ValueError) as exc:
        return JsonResponse({'error': f'JSON inválido: {exc}'}, status=400)

    if request.method == 'PATCH':
        current_data = model_to_dict(product, fields=ProductoForm.Meta.fields)
        current_data.update(data)
        data = current_data

    form = ProductoForm(data, instance=product)
    if form.is_valid():
        product = form.save()
        return JsonResponse(model_to_dict(product))
    return _form_errors(form)


# DELETE
@csrf_exempt
@require_http_methods(["DELETE", "POST"])
def product_delete_api(request, pk):
    product = get_object_or_404(Producto, pk=pk)
    product.delete()
    return JsonResponse({"deleted": True, "id": pk})
