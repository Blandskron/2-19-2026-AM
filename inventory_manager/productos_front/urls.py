from django.urls import path
from . import views


urlpatterns = [
    # PRODUCTOS
    path('products/', views.product_list, name='product_list_front'),
    path('products/create/', views.product_create, name='product_create_front'),
    path('products/edit/<int:id>/', views.product_update, name='product_update_front'),
    path('products/delete/<int:id>/', views.product_delete, name='product_delete_front'),
]
