from django.shortcuts import get_object_or_404
from productos.models import Producto
from productos.forms import ProductoForm
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt
from django.forms.models import model_to_dict


# =========================
# CRUD PRODUCTOS (JSON)
# =========================

# LIST / READ ALL
@require_http_methods(["GET"])
def product_list_api(request):
    products = list(Producto.objects.all().values())
    return JsonResponse(products, safe=False)


# READ ONE
def product_detail_api(request, id):
    product = get_object_or_404(Producto, id=id)
    return JsonResponse(model_to_dict(product), safe=False)


# CREATE
@csrf_exempt
@require_http_methods(["POST"])
def product_create_api(request):
    form = ProductoForm(request.POST)
    if form.is_valid():
        product = form.save()
        return JsonResponse(model_to_dict(product), status=201)
    return JsonResponse({"errors": form.errors}, status=400)


# UPDATE
@csrf_exempt
@require_http_methods(["PUT", "PATCH", "POST"])
def product_update_api(request, id):
    product = get_object_or_404(Producto, id=id)

    # Para PUT/PATCH: Django no llena request.POST, así que usamos POST como fallback simple.
    data = request.POST if request.method == "POST" else request.POST

    form = ProductoForm(data, instance=product)
    if form.is_valid():
        product = form.save()
        return JsonResponse(model_to_dict(product))
    return JsonResponse({"errors": form.errors}, status=400)


# DELETE
@require_http_methods(["DELETE", "POST"])
def product_delete_api(request, id):
    product = get_object_or_404(Producto, id=id)
    product.delete()
    return JsonResponse({"deleted": True, "id": id})
