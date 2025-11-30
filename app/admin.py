from django.contrib import admin
from .models import User ,ContactQuery,Product
# Register your models here.

admin.site.register(User)

@admin.register(ContactQuery)
class ContactQueryAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "created_at")
    search_fields = ("name", "email", "subject", "message")

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'price', 'stock', 'organic', 'is_active', 'created_at']
    list_filter = ['category', 'organic', 'is_active', 'created_at']
    search_fields = ['name', 'description', 'location']
    list_editable = ['price', 'stock', 'is_active']
    actions = ['activate_products', 'deactivate_products']
    
    def activate_products(self, request, queryset):
        queryset.update(is_active=True)
    activate_products.short_description = "Activate selected products"
    
    def deactivate_products(self, request, queryset):
        queryset.update(is_active=False)
    deactivate_products.short_description = "Deactivate selected products"
