from django.core.management.base import BaseCommand

from shop.models import Category, Product


class Command(BaseCommand):
    help = "Create demo categories and products for the shop."

    def handle(self, *args, **options):
        categories = {
            "electronics": "Electronics",
            "clothing": "Clothing",
            "books": "Books",
        }

        category_map = {}
        for slug, name in categories.items():
            category, _ = Category.objects.get_or_create(name=name, slug=slug)
            category_map[slug] = category

        products = [
            {
                "category": category_map["electronics"],
                "name": "Wireless Headphones",
                "slug": "wireless-headphones",
                "description": "Comfortable wireless headphones with clear sound and long battery life.",
                "price": "79.99",
                "sale_price": "59.99",
                "stock": 25,
                "available": True,
                "featured": True,
                "rating": "4.5",
            },
            {
                "category": category_map["electronics"],
                "name": "Smart Watch",
                "slug": "smart-watch",
                "description": "Track fitness, notifications, and daily activity from your wrist.",
                "price": "149.00",
                "sale_price": None,
                "stock": 25,
                "available": True,
                "featured": True,
                "rating": "4.8",
            },
            {
                "category": category_map["electronics"],
                "name": "USB-C Hub",
                "slug": "usb-c-hub",
                "description": "Compact USB-C hub with HDMI, USB, and charging support.",
                "price": "34.50",
                "sale_price": "24.99",
                "stock": 25,
                "available": True,
                "featured": False,
                "rating": "4.3",
            },
            {
                "category": category_map["clothing"],
                "name": "Cotton T-Shirt",
                "slug": "cotton-t-shirt",
                "description": "Soft everyday cotton t-shirt with a clean fit.",
                "price": "19.99",
                "sale_price": None,
                "stock": 25,
                "available": True,
                "featured": False,
                "rating": "4.0",
            },
            {
                "category": category_map["clothing"],
                "name": "Denim Jacket",
                "slug": "denim-jacket",
                "description": "Classic denim jacket for casual everyday wear.",
                "price": "89.00",
                "sale_price": "69.00",
                "stock": 25,
                "available": True,
                "featured": False,
                "rating": "4.2",
            },
            {
                "category": category_map["books"],
                "name": "Django for Beginners",
                "slug": "django-for-beginners",
                "description": "A friendly introduction to building web apps with Django.",
                "price": "29.99",
                "sale_price": None,
                "stock": 25,
                "available": True,
                "featured": True,
                "rating": "4.7",
            },
            {
                "category": category_map["books"],
                "name": "Clean Code",
                "slug": "clean-code",
                "description": "Practical guidance for writing readable and maintainable code.",
                "price": "39.50",
                "sale_price": None,
                "stock": 25,
                "available": True,
                "featured": True,
                "rating": "4.9",
            },
        ]

        created = 0
        updated = 0
        for data in products:
            _, was_created = Product.objects.update_or_create(
                slug=data["slug"],
                defaults=data,
            )
            if was_created:
                created += 1
            else:
                updated += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Seeded shop data: {created} created, {updated} updated."
            )
        )
