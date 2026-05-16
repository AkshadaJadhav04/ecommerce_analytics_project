from django.shortcuts import render

# Create your views here.
from rest_framework.decorators import api_view
from rest_framework.response import Response
from . models import product
from .serializers import  ProductSerializer
from django .db.models import Sum,Count,Avg
from orders.models import Order
from orders.models import OrderItem
from django.db.models import Sum
from django.db.models.functions import TruncMonth
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import permission_classes
import pandas as pd
from django.http import HttpResponse




@api_view(['GET', 'POST'])
def product_list(request):

    if request.method == 'GET':

        products = product.objects.all()

        serializer = ProductSerializer(
            products,
            many=True
        )

        return Response(serializer.data)

    elif request.method == 'POST':

        serializer = ProductSerializer(
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data)

        return Response(serializer.errors)




@api_view(['GET'])
def single_product(request, pk):

    products = product.objects.get(id=pk)

    serializer = ProductSerializer(products)

    return Response(serializer.data)


@api_view(['PUT'])
def update_product(request, pk):

    products = product.objects.get(id=pk)

    serializer = ProductSerializer(
        products,
        data=request.data
    )

    if serializer.is_valid():

        serializer.save()

        return Response(serializer.data)

    return Response(serializer.errors)


@api_view(['DELETE'])
def delete_product(request, pk):

    products = product.objects.get(id=pk)

    products.delete()

    return Response("Product Deleted Successfully")

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def dashboard(request):

    total_products = product.objects.count()

    total_orders = Order.objects.count()

    total_revenue = Order.objects.aggregate(
        Sum('total_amount')
    )

    low_stock = product.objects.filter(
        stock__lt=5
    ).count()

    data = {

        "total_products": total_products,

        "total_orders": total_orders,

        "total_revenue": total_revenue,

        "low_stock_products": low_stock
    }

    return Response(data)


@api_view(['GET'])
def top_products(request):

    products = OrderItem.objects.values(
        'product__product_name'
    ).annotate(
        total_sold=Sum('quantity')
    ).order_by('-total_sold')

    return Response(products)



@api_view(['GET'])
def monthly_revenue(request):
    revenue=Order.objects.annotate(
        month=TruncMonth('order_date')).values('month').annotate(
        total_revenue=Sum('total_amount')).order_by('month')
    return Response(revenue)



@api_view(['GET'])
def low_stock_products(request):
    products = product.objects.filter(
        stock__lt=5
    )

    serializer= ProductSerializer(
        products,
        many=True
    )

    return Response(serializer.data)


@api_view(['GET'])
def export_products(request):

    products = product.objects.all().values()

    df = pd.DataFrame(products)

    response = HttpResponse(
        content_type='text/csv'
    )

    response[
        'Content-Disposition'
    ] = 'attachment; filename="products.csv"'


    df.to_csv(
        path_or_buf=response,
        index=False
    )

    return response