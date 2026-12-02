from django.urls import path
from . import views

urlpatterns = [
    path("payment_success", views.payment_success, name="payment_success"),
    path("checkout", views.checkout, name="checkout"),
    path("billing_info", views.billing_info, name="billing_info"),
    path("proccess_order", views.proccess_order, name="proccess_order"),
    path("not_shipped_dash", views.not_shipped_dash, name="unshipped_dash"),
    path("shipped_dash", views.shipped_dash, name="shipped_dash"),
    path("orders/<int:pk>", views.orders, name="orders"),
]
