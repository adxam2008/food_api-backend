from rest_framework import viewsets
from django.http import JsonResponse  # Qo‘shildi
from .models import Food, Category, FoodItem, BookTable
from .serializers import FoodSerializer, CategorySerializer, FoodItemSerializer, BookTableSerializer

# === ViewSets ===
class FoodView(viewsets.ModelViewSet):
    queryset = Food.objects.all()
    serializer_class = FoodSerializer

class CategoryView(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

class FoodItemView(viewsets.ModelViewSet):
    queryset = FoodItem.objects.all()
    serializer_class = FoodItemSerializer

class BookTableView(viewsets.ModelViewSet):
    queryset = BookTable.objects.all()
    serializer_class = BookTableSerializer

def menu_list(request):
    data = [
        {"id": 1, "name": "Pizza", "price": 35000},
        {"id": 2, "name": "Burger", "price": 25000},
        {"id": 3, "name": "Lavash", "price": 30000},
    ]
    return JsonResponse(data, safe=False)
