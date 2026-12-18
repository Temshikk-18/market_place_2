from rest_framework import serializers
from .models import Category, Product, ProductImage


class CategoryNameSerializers(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['category_name']


class CategoryListSerializers(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'category_image', 'category_name']


class ProductImageSerializers(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ['product_image']


class ProductListSerializers(serializers.ModelSerializer):
    created_date = serializers.DateTimeField(format('%d-%m-%Y %H:%M'))

    class Meta:
        model = Product
        fields = ['id', 'product_name', 'is_official', 'price', 'created_date']


class ProductDetailSerializers(serializers.ModelSerializer):
    images = ProductImageSerializers(read_only=True, many=True)
    category = CategoryNameSerializers(read_only=True)
    created_date = serializers.DateTimeField(format('%d-%m-%Y %H:%M'))


    class Meta:
        model = Product
        fields = ['product_name', 'category', 'price', 'article_number',
                  'is_official', 'images', 'video', 'description', 'owner', 'created_date']


class ProductCreateSerializers(serializers.ModelSerializer):
    images = ProductImageSerializers(read_only=True, many=True)

    class Meta:
        model = Product
        fields = ['product_name', 'category', 'price', 'article_number',
                  'is_official', 'images', 'video', 'description']


class CategoryDetailSerializers(serializers.ModelSerializer):
    products = ProductDetailSerializers(read_only=True, many=True)
    class Meta:
        model = Category
        fields = ['category_name', 'products']