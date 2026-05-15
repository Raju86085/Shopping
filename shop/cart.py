from decimal import Decimal
from .models import Product

CART_SESSION_KEY = "cart"


class Cart:
    def __init__(self, request):
        self.session = request.session
        self.cart = self.session.setdefault(CART_SESSION_KEY, {})

    def add(self, product, quantity=1):
        pid = str(product.id)
        item = self.cart.get(pid, {"quantity": 0, "price": str(product.price)})
        item["quantity"] += quantity
        self.cart[pid] = item
        self.save()

    def set_quantity(self, product, quantity):
        pid = str(product.id)
        if quantity <= 0:
            self.cart.pop(pid, None)
        else:
            item = self.cart.get(pid, {"price": str(product.price)})
            item["quantity"] = quantity
            item.setdefault("price", str(product.price))
            self.cart[pid] = item
        self.save()

    def remove(self, product):
        self.cart.pop(str(product.id), None)
        self.save()

    def clear(self):
        self.session[CART_SESSION_KEY] = {}
        self.save()

    def save(self):
        self.session.modified = True

    def __iter__(self):
        ids = self.cart.keys()
        products = Product.objects.filter(id__in=ids)
        for product in products:
            data = self.cart[str(product.id)]
            yield {
                "product": product,
                "quantity": data["quantity"],
                "price": Decimal(data["price"]),
                "subtotal": Decimal(data["price"]) * data["quantity"],
            }

    def __len__(self):
        return sum(item["quantity"] for item in self.cart.values())

    @property
    def total(self):
        return sum(
            Decimal(item["price"]) * item["quantity"] for item in self.cart.values()
        )
