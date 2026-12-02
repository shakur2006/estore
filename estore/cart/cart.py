from emproxi.models import Product, Profile
class Cart():

    def __init__(self, request):
        self.session = request.session

        #get the current session if it exist
        cart = self.session.get('session_key')

        self.request = request


        # if the user is new get new one
        if 'session_key' not in request.session:
            cart = self.session['session_key'] = {}

        #make surecart is available
        self.cart = cart

    #adding new cart
    def add(self, product, quantity):
        product_id = str(product.id)
        product_qty = str(quantity)

        #logic
        if product_id in self.cart:
            self.cart[product_id] += int(quantity)
        else:
            #self.cart[product_id] = {'price':str(product.price)}
            self.cart[product_id] = int(product_qty)
        self.session.modified = True

        # deal with logged in user
        if self.request.user.is_authenticated:
            # ----- get current user profile
            current_user = Profile.objects.filter(user__id = self.request.user.id)
            carty = str(self.cart)
            carty = carty.replace("\' ", "\" ")
            current_user.update(old_cart = str(carty))

    # get theength of the cart
    def __len__(self):
        return len(self.cart)

    #get the summaryt of the cart
    def get_prods(self):
        #get ids from cart
        product_ids = self.cart.keys()

        #lookup product from DB
        products = Product.objects.filter(id__in=product_ids)

        #return those products
        return products

    #get the quantity of the product
    def get_quants(self):
        quantities = self.cart
        return quantities

    # update the cart
    def update(self, product, quantity):
        product_id = str(product)
        product_qty = int(quantity)

        #get the cart 
        ourcart = self.cart

        #update dictiionary
        ourcart[product_id] = product_qty

        self.session.modified = True

        thing = self.cart


        if self.request.user.is_authenticated:
            # Get the current user profile
            current_user = Profile.objects.filter(user__id=self.request.user.id)
            # Convert {'3':1, '2':4} to {"3":1, "2":4}
            carty = str(self.cart)
            carty = carty.replace("\'", "\"")
            # Save carty to the Profile Model
            current_user.update(old_cart=str(carty))
        return thing
                

    # ----- delete product in a cart ----- #
    def delete(self, product):
        product_id = str(product)
        # Delete from dictionary/cart
        if product_id in self.cart:
            del self.cart[product_id]

        self.session.modified = True

        # Deal with logged in user
        if self.request.user.is_authenticated:
            # Get the current user profile
            current_user = Profile.objects.filter(user__id=self.request.user.id)
            # Convert {'3':1, '2':4} to {"3":1, "2":4}
            carty = str(self.cart)
            carty = carty.replace("\'", "\"")
            # Save carty to the Profile Model
            current_user.update(old_cart=str(carty))

    # ----- calculate the total cost of  goods ----- #
    def cart_total(self):
        # ----- get product ids
        product_ids = self.cart.keys()

        # ----- look up product in the objects
        products = Product.objects.filter(id__in = product_ids)
        quantities = self.cart
        total = 0

        for key, value in quantities.items():
            key = int(key)
            for product in products:
                if product.id == key:
                    total = total + (product.price * value)
        return total


    # ----- adding new cart ----- #
    def db_add(self, product, quantity):
        product_id = str(product)
        product_qty = str(quantity)
    
        #logic
        if product_id in self.cart:
            self.cart[product_id] += int(quantity)
        else:
            #self.cart[product_id] = {'price':str(product.price)}
            self.cart[product_id] = int(product_qty)
        self.session.modified = True
    
        # deal with logged in user
        if self.request.user.is_authetnticated:
            # ----- get current user profile
            current_user = Profile.objects.filter(user__id = self.request.user.id)
            carty = str(self.cart)
            carty = carty.replace("\' ", "\" ")
            current_user.update(old_cart = str(carty))
    