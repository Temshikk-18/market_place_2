from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import generics, viewsets, permissions
from rest_framework.filters import SearchFilter, OrderingFilter
from .permissions import IsOwnerPermission
from .filters import ProductFilter
from .models import Category, Product, ProductImage
from .serializers import (CategoryListSerializers, CategoryDetailSerializers,
                          ProductListSerializers, ProductDetailSerializers, ProductCreateSerializers)


class CategoryListAPISet(generics.ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategoryListSerializers


class CategoryDetailAPISet(generics.RetrieveAPIView):
    queryset = Category.objects.all()
    serializer_class = CategoryDetailSerializers


class ProductListViewSet(generics.ListAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductListSerializers
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = ProductFilter
    search_fields = ['product_name', 'article_number', 'description']
    ordering_fields = ['price', 'created_date', 'product_name']


class ProductDetailViewSet(generics.RetrieveAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductDetailSerializers


class ProductCreateAPIView(generics.CreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductCreateSerializers
    permission_classes = [permissions.IsAuthenticated, IsOwnerPermission]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user.id)


class ProductUpdateAPIView(generics.UpdateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductCreateSerializers

class ProductDeleteAPIView(generics.DestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductCreateSerializers