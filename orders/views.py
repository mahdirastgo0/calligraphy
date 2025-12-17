from django.shortcuts import render, redirect
from .models import Order, OrderItem
from cart.cart import items, clear

def checkout(request):
    lines, total = items(request.session)
    if not lines:
        return redirect("cart:detail")

    if request.method == "POST":
        full_name = request.POST.get("full_name","").strip()
        phone = request.POST.get("phone","").strip()
        address = request.POST.get("address","").strip()

        if not (full_name and phone and address):
            return render(request, "orders/checkout.html", {"lines": lines, "total": total, "error": "همه فیلدها را پر کن"})

        order = Order.objects.create(
            user=request.user if request.user.is_authenticated else None,
            full_name=full_name,
            phone=phone,
            address=address,
        )
        for l in lines:
            p = l["product"]
            OrderItem.objects.create(
                order=order,
                product_title=p.title,
                unit_price=p.price,
                qty=l["qty"],
            )

        clear(request.session)
        return redirect("orders:success", order_id=order.id)

    return render(request, "orders/checkout.html", {"lines": lines, "total": total})

def success(request, order_id):
    return render(request, "orders/success.html", {"order_id": order_id})
