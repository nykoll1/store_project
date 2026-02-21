from django import forms
from .models import Product, Category, ProductImage
from django.db.models import Count
from django.forms import inlineformset_factory

class ProductCreateForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['title', 'description', 'price', 'quantity', 'category']

        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control'}),
            'price': forms.NumberInput(attrs={'class': 'form-control'}),
            'quantity': forms.NumberInput(attrs={'class': 'form-control'}),
            'category': forms.Select(attrs={'class': 'form-conrol'}),
        }


class ProductUpdateForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = '__all__'

        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control'}),
            'price': forms.NumberInput(attrs={'class': 'form-control'}),
            'quantity': forms.NumberInput(attrs={'class': 'form-control'}),
            'is_available': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

def global_data(request):
    return {
        "last_products": Product.objects.order_by("-created_at")[:5],
        "categories": Category.objects.annotate(
            product_count=Count("products")
        ).filter(product_count__gt=0)
    }
ProductImageFormSet = inlineformset_factory(
    Product,
    ProductImage,
    fields=("image",),
    extra=1,
    can_delete=True
)