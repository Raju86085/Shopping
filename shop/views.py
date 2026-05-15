from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Q
from .models import Product, Category, OrderItem
from .cart import Cart
from .forms import CheckoutForm
from .emails import send_order_emails


def product_list(request, category_slug=None):
    categories = Category.objects.all()
    products = Product.objects.filter(available=True)
    active_category = None
    query = request.GET.get("q", "").strip()

    if category_slug:
        active_category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=active_category)

    if query:
        products = products.filter(
            Q(name__icontains=query) | Q(description__icontains=query)
        )

    featured = Product.objects.filter(available=True, featured=True)[:4] if not (category_slug or query) else None

    return render(
        request,
        "shop/product_list.html",
        {
            "categories": categories,
            "products": products,
            "active_category": active_category,
            "query": query,
            "featured": featured,
        },
    )


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, available=True)
    related = (
        Product.objects.filter(category=product.category, available=True)
        .exclude(id=product.id)[:4]
    )
    return render(
        request, "shop/product_detail.html", {"product": product, "related": related}
    )


def cart_detail(request):
    return render(request, "shop/cart.html", {"cart": Cart(request)})


def cart_add(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    qty = int(request.POST.get("quantity", 1))
    Cart(request).add(product, qty)
    messages.success(request, f"Added {product.name} to cart.")
    return redirect("shop:cart_detail")


def cart_update(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    qty = int(request.POST.get("quantity", 1))
    cart = Cart(request)
    cart.set_quantity(product, qty)
    return redirect("shop:cart_detail")


def cart_remove(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    Cart(request).remove(product)
    return redirect("shop:cart_detail")


def checkout(request):
    cart = Cart(request)
    if len(cart) == 0:
        messages.warning(request, "Your cart is empty.")
        return redirect("shop:product_list")

    if request.method == "POST":
        form = CheckoutForm(request.POST)
        if form.is_valid():
            order = form.save()
            for item in cart:
                OrderItem.objects.create(
                    order=order,
                    product=item["product"],
                    quantity=item["quantity"],
                    price=item["price"],
                )
            cart.clear()
            try:
                send_order_emails(order)
                messages.success(request, f"Confirmation email sent to {order.email}")
            except Exception as e:
                messages.warning(request, f"Order placed, but email failed: {e}")
            return render(request, "shop/order_complete.html", {"order": order})
    else:
        form = CheckoutForm()
    return render(request, "shop/checkout.html", {"form": form, "cart": cart})


