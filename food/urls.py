from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import FoodView, CategoryView, FoodItemView, BookTableView

router = DefaultRouter()
router.register(r'food', FoodView)
router.register(r'category', CategoryView)
router.register(r'food-items', FoodItemView)
router.register(r'book-table', BookTableView)

urlpatterns = [
    path('', include(router.urls)),
]
