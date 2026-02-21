from django.contrib import admin
from .models import Product, ProductImage

# Register your models here.
from .models import Category, Product
admin.site.register(Category)
class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 3
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    inlines = [ProductImageInline]