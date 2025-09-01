from rest_framework import serializers
from .models import Category, Items

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'description']

class ItemSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        source='category',   # maps to the ForeignKey
        write_only=True
    )

    class Meta:
        model = Items
        fields = ['id', 'category','category_id', 'image', 'name', 'description','price', 'add_date', 'update_date']
