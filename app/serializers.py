from rest_framework import serializers
from .models import User, CropEntry, CropImage, Product


# ============================
# User Serializer
# ============================
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = "__all__"

from .models import CropEntry, CropImage

class CropImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = CropImage
        fields = ['image']

class CropEntrySerializer(serializers.ModelSerializer):
    images = CropImageSerializer(many=True, read_only=True)

    class Meta:
        model = CropEntry
        fields = '__all__'

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = [
            'id', 'name', 'description', 'price', 'original_price', 
            'category', 'location', 'rating', 'reviews', 'stock',
            'organic', 'discount', 'image', 'image_url', 'is_active',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at', 'discount']


class CropImageSerializer(serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField()
    
    class Meta:
        model = CropImage
        fields = ['id', 'image', 'image_url']
    
    def get_image_url(self, obj):
        request = self.context.get('request')
        if obj.image and request:
            return request.build_absolute_uri(obj.image.url)
        return None

class CropEntrySerializer(serializers.ModelSerializer):
    images = CropImageSerializer(many=True, read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    
    class Meta:
        model = CropEntry
        fields = [
            'id', 'cropName', 'location', 'quantity', 
            'priceByAI', 'grade', 'finalAmount', 'status',
            'status_display', 'created_at', 'images'
        ]
        read_only_fields = ['created_at']