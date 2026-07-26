from django.shortcuts import render, get_object_or_404

from cart.forms import CartAddProductForm
from .models import Category, Product
from .recemmender import Recommender


def product_list(request, category_slug=None):
    template_name = 'shop/product/list.html'
    category = None
    categories = Category.objects.all()
    products = Product.objects.filter(available=True)
    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=category)
    context = {
        'products': products,
        'categories': categories,
        'category': category
    }
    return render(request, template_name, context)


def product_detail(request, pk, slug):
    template_name = 'shop/product/detail.html'
    product = get_object_or_404(Product, pk=pk, slug=slug, available=True)
    cart_product_form = CartAddProductForm()
    r = Recommender()
    recommended_products = r.suggest_products_for([product], 4)
    context = {
        'product': product,
        'cart_product_form': cart_product_form,
        'recommended_products': recommended_products
    }
    return render(request, template_name, context)