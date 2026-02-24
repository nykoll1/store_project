from django.db.models import Count
from django.urls import reverse_lazy
from django.views.generic import (
    TemplateView,
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView
)

from .models import Product, Category
from .forms import ProductCreateForm, ProductUpdateForm, ProductImageFormSet
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import get_object_or_404, redirect
from django.views import View

class HomeView(TemplateView):
    template_name = "home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context["products"] = Product.objects.filter(is_available=True)[:3]

        context["categories"] = Category.objects.annotate(
            product_count=Count("products")
        ).filter(product_count__gt=0)

        return context
class SaleProductsView(ListView):
    model = Product
    template_name = "sale.html"
    context_object_name = "products"
    paginate_by = 3

    def get_queryset(self):
        return Product.objects.filter(
            is_sale=True,
            is_available=True
        )
class CategoryProductsView(ListView):
    model = Product
    template_name = "category_products.html"
    context_object_name = "products"
    paginate_by = 3

    def get_queryset(self):
        return Product.objects.filter(
            category_id=self.kwargs["id"],
            is_available=True
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["category"] = Category.objects.get(id=self.kwargs["id"])
        return context
class ProductDetailView(DetailView):
    model = Product
    template_name = "product_detail.html"
    context_object_name = "product"
    pk_url_kwarg = "id"

class ProductCreateView(CreateView):
    model = Product
    form_class = ProductCreateForm
    template_name = "product_form.html"
    success_url = reverse_lazy("home")
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.POST:
            context["images_formset"] = ProductImageFormSet(self.request.POST, self.request.FILES)
        else:
            context["images_formset"] = ProductImageFormSet()
        return context

    def form_valid(self, form):
        context = self.get_context_data()
        images_formset = context["images_formset"]

        self.object = form.save()
        if images_formset.is_valid():
            images_formset.instance = self.object
            images_formset.save()
            return super().form_valid(form)

        return self.form_invalid(form)

class ProductUpdateView(UpdateView):
    model = Product
    form_class = ProductUpdateForm
    template_name = "product_form.html"
    pk_url_kwarg = "id"
    success_url = reverse_lazy("home")
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.POST:
            context["images_formset"] = ProductImageFormSet(
                self.request.POST,
                self.request.FILES,
                instance=self.object
            )
        else:
            context["images_formset"] = ProductImageFormSet(instance=self.object)
        return context

    def form_valid(self, form):
        context = self.get_context_data()
        images_formset = context["images_formset"]

        self.object = form.save()

        if images_formset.is_valid():
            images_formset.instance = self.object
            images_formset.save()
            return super().form_valid(form)

        return self.form_invalid(form)

    
class ProductDeleteView(DeleteView):
    model = Product
    pk_url_kwarg = "id"
    success_url = reverse_lazy("home")
class ShopProductsView(ListView):
    model = Product
    template_name = "shop.html"
    context_object_name = "products"
    paginate_by = 3 
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["categories"] = Category.objects.annotate(
            product_count=Count("products")
        )
        return context
class ToggleWishlistView(LoginRequiredMixin, View):
    def post(self, request, id):
        product = get_object_or_404(Product, id=id)

        if request.user in product.wishlist.all():
            product.wishlist.remove(request.user)
        else:
            product.wishlist.add(request.user)

        return redirect("product_detail", id=id)


class WishlistView(LoginRequiredMixin, ListView):
    template_name = "wishlist.html"
    context_object_name = "products"

    def get_queryset(self):
        return self.request.user.wishlist_products.all()