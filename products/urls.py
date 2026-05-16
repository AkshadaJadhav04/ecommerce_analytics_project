from django.urls import path

from .views import product_list, single_product, update_product, delete_product, dashboard, top_products, \
    monthly_revenue, low_stock_products,export_products

urlpatterns = [

    path(
        'products/',
        product_list
    ),

    path(
        'products/<int:pk>/',
        single_product
    ),
    path(
        'products/update/<int:pk>/',
        update_product
    ),
    path(
        'products/delete/<int:pk>/',
        delete_product
    ),
    path(
        'dashboard/',dashboard ),

    path(
        'top_products/',
        top_products
    ),
    path(
        'monthly_revenue/',
        monthly_revenue
    ),
    path(
        'low_stock/',
        low_stock_products
    ),
    path(
        'export_products/',
        export_products
    ),
]