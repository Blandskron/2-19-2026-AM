from django.urls import path
from . import views

urlpatterns = [
    # API
    path("products/", views.product_list_api, name="product_list_back"),
    path("products/<int:id>/", views.product_detail_api, name="product_detail_back"),
    path("products/create/", views.product_create_api, name="product_create_back"),
    path("products/<int:id>/update/", views.product_update_api, name="product_update_back"),
    path("products/<int:id>/delete/", views.product_delete_api, name="product_delete_back"),
]
