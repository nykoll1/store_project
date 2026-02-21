from django.db.models import Count
from .models import Product, Category

def global_data(request):
    return {
        "last_products": Product.objects.order_by("-created_at")[:5],
        "categories": Category.objects.annotate(
            product_count=Count("products")
        )
    }