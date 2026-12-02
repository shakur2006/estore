from django.shortcuts import render, redirect
from cart.cart import Cart
from .models import ShippingAddress, Order, OrderItem
from .forms import ShippingForm, PaymentForm
from django.contrib import messages
from django.contrib.auth.models import User
from emproxi.models import Product, Profile
import datetime
# Create your views here.


# ----- Payment Success ----- #
def payment_success(request):
    return render(request, "payment_success.html", {})


# ----- Checkout ----- #
def checkout(request):
    cart = Cart(request)
    cart_prods = cart.get_prods
    cart_qty = cart.get_quants
    totals = cart.cart_total()

    if request.user.is_authenticated:
        # ----- Check out as a logged n user
        shipping_user = ShippingAddress.objects.get(user__id=request.user.id)
        shipping_form = ShippingForm(request.POST or None, instance=shipping_user)
        return render(
            request,
            "checkout.html",
            {
                "cart_prods": cart_prods,
                "cart_qty": cart_qty,
                "totals": totals,
                "shipping_form": shipping_form,
            },
        )
    else:
        # ----- Check out a guess
        shipping_form = ShippingForm(request.POST or None)
        return render(
            request,
            "checkout.html",
            {
                "cart_prods": cart_prods,
                "cart_qty": cart_qty,
                "totals": totals,
                "shipping_form": shipping_form,
            },
        )


# ----- Billing Information ----- #
def billing_info(request):
    if request.POST:
        cart = Cart(request)
        cart_prods = cart.get_prods
        cart_qty = cart.get_quants
        totals = cart.cart_total()

        # create a shipping session with shipping info
        my_shipping = request.POST
        request.session["my_shipping"] = my_shipping

        if request.user.is_authenticated:
            billing_form = PaymentForm()
            return render(
                request,
                "billing_info.html",
                {
                    "cart_prods": cart_prods,
                    "cart_qty": cart_qty,
                    "totals": totals,
                    "shipping_info": request.POST,
                    "billing_form": billing_form,
                },
            )
        else:
            pass
        shipping_form = request.POST
        billing_form = PaymentForm()
        return render(
            request,
            "billing_info.html",
            {
                "cart_prods": cart_prods,
                "cart_qty": cart_qty,
                "totals": totals,
                "shipping_form": shipping_form,
                "billing_form": billing_form,
            },
        )

    else:
        messages.success(request, "Access denied !")
        return redirect("home")


# ----- Proccess Order ----- #
def proccess_order(request):
    if request.POST:
        # Get the cart
        cart = Cart(request)
        cart_products = cart.get_prods
        qty = cart.get_quants
        totals = cart.cart_total  # get billing form from our last page
        payment_form = PaymentForm(request.POST or None)

        # get shipping form from our last pasge
        my_shipping = request.session.get("my_shipping")
        # Gather Order Info
        full_name = my_shipping["shipping_full_name"]
        email = my_shipping["shipping_email"]
        # create shiipping Address from My shipppiing info
        shipping_address = f"{my_shipping['shipping_address1']}\n{my_shipping['shipping_address2']}\n{my_shipping['shipping_city']}\n{my_shipping['shipping_state']}\n{my_shipping['shipping_zipcode']}\n{my_shipping['shipping_country']}"
        amount_paid = totals

        # create an order
        if request.user.is_authenticated:
            # logged in
            user = request.user

            # create order
            create_order = Order(
                user=user,
                full_name=full_name,
                shipping_address=shipping_address,
                amount_paid=amount_paid,
            )

            # save oorder
            create_order.save()

            # get order id
            order_id = create_order.pk

            # loop over the poduct id
            for product in cart_products():
                # get pproduct id
                product_id = product.id

                if product.on_sale:
                    price = product.sale_price
                else:
                    price = product.price

                # get qunatty
                for key, value in qty().items():
                    if int(key) == product.id:
                        # create order_tem
                        create_order_item = OrderItem(
                            order=order_id,
                            product=product_id,
                            user=user,
                            qunatity=value,
                            price=price,
                        )
                        create_order_item.save()

            # delete oour cart
            for key in list(request.session.keys()):
                if key == "session_key":
                    # dlete the key
                    del request.session[key]

            # delete cart from database
            current_user = Profile.objects.filter(user__id=request.user.id)
            current_user.update(old_cart="")

            messages.success(request, "Order Placed!")
            return redirect("home")

        else:
            # not logged in or authenttiiicated
            # create order
            create_order = Order(
                user=user,
                full_name=full_name,
                shipping_address=shipping_address,
                amount_paid=amount_paid,
            )

            # save oorder
            create_order.save()
            # get order id
            order_id = create_order.pk

            # loop over the poduct id
            for product in cart_products():
                # get pproduct id
                product_id = product.id

                if product.on_sale:
                    price = product.sale_price
                else:
                    price = product.price

                    # get qunatty
                    for key, value in qty().items():
                        if int(key) == product.id:
                            # create order_tem
                            create_order_item = OrderItem(
                                order=order_id,
                                product=product_id,
                                user=user,
                                qunatity=value,
                                price=price,
                            )
                            create_order_item.save()

            # delete oour cart
            for key in list(request.session.keys()):
                if key == "session_key":
                    # dlete the key
                    del request.session[key]

            messages.success(request, "Order Placed!")
            return redirect("home")

    else:
        messages.success(request, "Access denied !")
        return redirect("home")


def not_shipped_dash(request):
    if request.user.is_authenticated and request.user.is_superuser:
        orders = Order.objects.filter(shipped=False)
        if request.POST:
            status = request.POST["shipping_status"]
            num = request.POST["num"]
            # Get the order
            order = Order.objects.filter(id=num)
            # grab Date and time
            now = datetime.datetime.now()
            # update order
            order.update(shipped=True, date_shipped=now)
            # redirect
            messages.success(request, "Shipping Status Updated")
            return redirect("home")

        return render(request, "not_shipped_dash.html", {"orders": orders})
    else:
        messages.success(request, "Access Denied")
        return redirect("home")


def shipped_dash(request):
    if request.user.is_authenticated and request.user.is_superuser:
        orders = Order.objects.filter(shipped=True)
        if request.POST:
            status = request.POST["shipping_status"]
            num = request.POST["num"]
            # grab the order
            order = Order.objects.filter(id=num)
            # grab Date and time
            now = datetime.datetime.now()
            # update order
            order.update(shipped=False)
            # redirect
            messages.success(request, "Shipping Status Updated")
            return redirect("home")

        return render(request, "shipped_dash.html", {"orders": orders})
    else:
        messages.success(request, "Access Denied")
        return redirect("home")


def orders(request, pk):
    if request.user.is_authenticated and request.user.is_superuser:
        order = Order.objects.get(id=pk)
        items = OrderItem.objects.filter(order=pk)

        if request.POST:
            status = request.POST["shipping_status"]
            if status == "true":
                order = Order.objects.filter(id=pk)
                # update the status
                order.update(shipped=True)
            else:
                order = Order.objects.filter(id=pk)
                # update the status
                now = datetime.datetime.now()
                order.update(shipped=False, date_shipped=now)
        messages.success(request, "Shipping Status Updated")

        return render(request, "orders.html", {"order": order, "items": items})

    else:
        messages.success(request, "Access denied .....")
        return redirect("home")
