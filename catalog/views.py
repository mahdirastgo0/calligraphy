from django.shortcuts import render, get_object_or_404
from .models import Product

def product_list(request):
    qs = Product.objects.all().order_by("-id")
    q = (request.GET.get("q") or "").strip()
    if q:
        qs = qs.filter(title__icontains=q)
    return render(request, "catalog/product_list.html", {"products": qs, "q": q})

def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)
    return render(request, "catalog/product_detail.html", {"product": product})
