from catalog.models import Product

CART_SESSION_KEY = "cart"

def get_cart(session):
    return session.get(CART_SESSION_KEY, {})

def add(session, product_id: int, qty: int = 1):
    cart = get_cart(session)
    pid = str(product_id)
    cart[pid] = cart.get(pid, 0) + qty
    session[CART_SESSION_KEY] = cart
    session.modified = True

def remove(session, product_id: int):
    cart = get_cart(session)
    pid = str(product_id)
    if pid in cart:
        del cart[pid]
        session[CART_SESSION_KEY] = cart
        session.modified = True

def clear(session):
    session[CART_SESSION_KEY] = {}
    session.modified = True

def items(session):
    cart = get_cart(session)
    pids = [int(pid) for pid in cart.keys()]
    products = Product.objects.filter(id__in=pids)
    prod_map = {p.id: p for p in products}

    result = []
    total = 0
    for pid_str, qty in cart.items():
        pid = int(pid_str)
        p = prod_map.get(pid)
        if not p:
            continue
        line = p.price * qty
        total += line
        result.append({"product": p, "qty": qty, "line_total": line})
    return result, total
