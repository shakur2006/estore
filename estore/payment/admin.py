from django.contrib import admin
from .models import ShippingAddress, Order, OrderItem
from django.contrib.auth.models import User

# ----- Registring Shipping models ----- #
admin.site.register(ShippingAddress)
admin.site.register(Order)
admin.site.register(OrderItem)


# ----- Create an Order Inlne Item ----- #
class OrderItemInlne(admin.StackedInline):
    model = OrderItem
    extra = 0


# ----- Extend out order model ----- #
class OrderAdmin(admin.ModelAdmin):
    model = Order
    readonly_fields = ["date_ordered"]
    fields = [
        "user",
        "full_name",
        "email",
        "shipping_address",
        "amount_paid",
        "date_ordered",
        "shipped",
        "date_shipped",
    ]
    inlines = [OrderItemInlne]


# ----- Unregister our order model ----- #
admin.site.unregister(Order)

# ----- Re-register our order model ----- #
admin.site.register(Order, OrderAdmin)
