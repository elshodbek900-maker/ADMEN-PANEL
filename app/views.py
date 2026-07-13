from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response

# get post put delete

@api_view(["GET"])
def Cars(request):
    cars_list = [
        {"id": 1, "name": "Gentra", "price": 13000},
        {"id": 2, "name": "Malibu 2", "price": 32000},
        {"id": 3, "name": "Cobalt", "price": 11500},
        {"id": 4, "name": "Tahoe", "price": 85000},
        {"id": 5, "name": "BYD Song Plus", "price": 30000},
        {"id": 6, "name": "Tracker 2", "price": 21000},
        {"id": 7, "name": "Onix", "price": 15500},
        {"id": 8, "name": "Captiva 5", "price": 28000},
        {"id": 9, "name": "Equinox", "price": 35000},
        {"id": 10, "name": "Damaz", "price": 8000},
        {"id": 11, "name": "Labo", "price": 8500},
        {"id": 12, "name": "BYD Han", "price": 45000},
        {"id": 13, "name": "BYD Destroyer 05", "price": 22000},
        {"id": 14, "name": "Kia K5", "price": 33000},
        {"id": 15, "name": "Hyundai Sonata", "price": 31000},
        {"id": 16, "name": "Toyota Prado", "price": 75000},
        {"id": 17, "name": "Mercedes-Benz S-Class", "price": 120000},
        {"id": 18, "name": "BMW X6", "price": 95000},
        {"id": 19, "name": "Audi Q7", "price": 80000},
        {"id": 20, "name": "Tesla Model Y", "price": 42000}
    ]
    return Response(cars_list)
