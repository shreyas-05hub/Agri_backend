from django.contrib import admin
from .models import (
    User,
    ContactQuery,
    Product,
    CropEntry,
    CropImage
)

# ============================
#   USER ADMIN
# ============================
admin.site.register(User)


# ============================
#   CONTACT QUERY ADMIN
# ============================
@admin.register(ContactQuery)
class ContactQueryAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "created_at")
    search_fields = ("name", "email", "subject", "message")


# ============================
#   PRODUCT ADMIN
# ============================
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


# ============================
#   CROP ENTRY ADMIN
# ============================
@admin.register(CropEntry)
class CropEntryAdmin(admin.ModelAdmin):
    list_display = ["cropName", "location", "quantity", "priceByAI", "grade", "finalAmount", "status", "created_at"]
    list_filter = ["status", "location", "grade", "created_at"]
    search_fields = ["cropName", "location"]
    list_editable = ["status"]


# ============================
#   CROP IMAGE ADMIN
# ============================
@admin.register(CropImage)
class CropImageAdmin(admin.ModelAdmin):
    list_display = ["crop", "image"]
    search_fields = ["crop__cropName"]
