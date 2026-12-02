from django.shortcuts import render, redirect, get_object_or_404
from .cart import Cart
from emproxi.models import Product
from django.http import JsonResponse
from django.contrib import messages


def cart_summary(request):
    cart = Cart(request)
    cart_prods = cart.get_prods
    cart_qty = cart.get_quants
    totals = cart.cart_total()
    return render(request, 'cart_summary.html', {'cart_prods': cart_prods, 'cart_qty':cart_qty, 'totals':totals} )

def cart_add(request):
    
    #get the cart
    cart = Cart(request)
    
    #test ofr cart post
    if request.POST.get('action') == 'post':
        
        #get stuff
        product_id = int(request.POST.get('product_id'))
        product_qty = int(request.POST.get('product_qty'))
        
        #look up product in the DB
        product = get_object_or_404(Product, id = product_id)
        
        #save cart int the session
        cart.add(product =product , quantity= product_qty)

        #get cart quantity
        cart_quantity = cart.__len__()
        
        #return response
        #response = JsonResponse({'product_name': product.product_name})
        response = JsonResponse({'qty': cart_quantity})

        messages.success(request, ("Product succesfully added to cart...."))
        return response

#delete cart
def cart_delete(request):
    cart = Cart(request)
    if request.POST.get('action') == 'post':
        product_id = int(request.POST.get('product_id'))
        # ----- call delete function
        cart.delete(product=product_id)

        # ----- return redirect
        response = JsonResponse({'product': product_id})
        messages.success(request, ("product removed from shopping cart...."))
        return response
    return redirect('cart_summary', {})

def cart_update(request):
    cart = Cart(request)
    if request.POST.get('action') == 'post':
        product_id = int(request.POST.get('product_id'))
        product_qty = int(request.POST.get('product_qty'))
        cart.update(product=product_id, quantity=product_qty)
        response = JsonResponse({'qty':product_qty})
        messages.success(request, ('Your cart has beeen updated....'))
        return response
    return redirect('cart_summary', {})


