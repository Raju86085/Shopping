from django.contrib import admin
from .models import Category, Product, Order, OrderItem


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["name", "slug"]
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ["name", "category", "price", "sale_price", "stock", "available", "featured", "rating"]
    list_filter = ["available", "featured", "category"]
    list_editable = ["price", "sale_price", "stock", "available", "featured"]
    prepopulated_fields = {"slug": ("name",)}


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ["id", "customer_name", "email", "paid", "created_at"]
    list_filter = ["paid", "created_at"]
    inlines = [OrderItemInline]
