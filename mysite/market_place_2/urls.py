from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (CategoryListAPISet, CategoryDetailAPISet,
                    ProductListViewSet, ProductDetailViewSet,
                    ProductCreateAPIView, ProductDeleteAPIView,
                    ProductUpdateAPIView)


urlpatterns = [
    path('category/', CategoryListAPISet.as_view(), name='category_list'),
    path('category/<int:pk>/', CategoryDetailAPISet.as_view(), name='category_detail'),
    path('product/',ProductListViewSet.as_view(), name='product_list'),
    path('product/<int:pk>/', ProductDetailViewSet.as_view(), name='product_detail'),
    path('product/<int:pk>/update/', ProductUpdateAPIView.as_view(), name='product_update'),
    path('product/<int:pk>/delete/', ProductDeleteAPIView.as_view(), name='product_delete'),
    path('product/create/', ProductCreateAPIView.as_view(), name='product_create'),
]