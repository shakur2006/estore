from .cart import Cart

# create a context processor so that our cart cart can work on all pages
def cart(request):
    #return the defualt data from our cart
    return {'cart': Cart(request)}