from django.shortcuts import redirect, render, get_object_or_404
from django.views.decorators.http import require_POST
from catalog.models import Product
from .cart import add, remove, items

@require_POST
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    add(request.session, product.id, qty=1)
    return redirect("cart:detail")

def detail(request):
    lines, total = items(request.session)
    return render(request, "cart/cart_detail.html", {"lines": lines, "total": total})

@require_POST
def remove_from_cart(request, product_id):
    remove(request.session, product_id)
    return redirect("cart:detail")
