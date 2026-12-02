from os import strerror

from django.shortcuts import render, redirect
from .models import Product, Category, Profile
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django import forms
from .forms import SignupForm, UserUpdateForm, UpdatePasswordForm,UserInfoForm
from django.db.models import Q
import json
from cart.cart import Cart
from payment.forms import ShippingForm
from payment.models import ShippingAddress


# ----- Home View ------ #
def home(request):
    products = Product.objects.all()
    return render(request, 'home.html', {'products': products})


# ------ About View ------ #
def about(request):
    return render (request, 'about.html', {})


# ----- Login View ----- #ls
def login_user(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            # ----- Do some shopping vcart stuff
            current_user = Profile.objects.get(user__id = request.user.id)

            # ----- GET THIER saved cart from data base
            saved_cart = current_user.old_cart

            # ----- convert Db string ton python dictionary
            if saved_cart:
                # ----- convert to dictionary using json
                converted_cart = json.loads(saved_cart)
                cart = Cart(request)

                for key,value in converted_cart.item():
                    cart.db_add(product=key, quantity=value)

            messages.success(request, "you have been logged in ...")
            return redirect('home')
        else:
            messages.success(request, "Invalid login ...")
            return redirect('login')
    return render (request, 'login.html', {})


# ----- Logout View ----- #
def logout_user(request):
    logout(request)
    messages.success(request, ('you have been logged out ...'))
    return redirect('home')


# ----- Register View ----- #
def register_user(request):
    form = SignupForm()
    if request.method == 'POST':
        form = SignupForm(request.POST)

        if form.is_valid:
            form.save()
            username= form.cleaned_data['username']
            password= form.cleaned_data['password1']
            #login user

            user = authenticate(username=username, password=password)
            login(request, user)
            messages.success(request, ("you have registered successfully...."))
            return redirect('home')
        else:
            messages.success(request, ("woops there was an error ...."))
            return redirect('register')
    else:
        return render(request, 'register.html', {'form':form})


# ----- Product Page View ----- #
def product_page(request, pk):
    product =Product.objects.get(pk=pk)
    return render(request, 'product.html', {'product':product})


# ----- Category View ----- #
def category(request, foo):
    foo = foo.replace('-', '')
    try:
        category = Category.objects.get(cat_name=foo)
        products = Product.objects.filter(category=category)
        return render(request, 'home.html', {'products': products,'category': category})
    except:
        messages.success(request, ("that category does not exist..."))
        return redirect('home')


# ----- Category Summary View ----- #
def category_summary(request):
    categories = Category.objects.all()
    return render(request, 'category_summary.html', {'categories': categories})


# ----- Update User View ----- #
def update_user(request):
    if request.user.is_authenticated:
        current_user = User.objects.get(id = request.user.id)
        user_form = UserUpdateForm(request.POST or None, instance=current_user)
        if user_form.is_valid():
            user_form.save()
            login(request, current_user)
            messages.success(request, ("you have successfully update your profile ...."))
            return redirect('home')
        return  render(request, 'update_user.html', {'user_form': user_form})

    else:
        messages.success(request, ("you must be logged in to update your profile ...."))
        return redirect('login')


# ----- Update Passwird View ----- #
def update_password(request):
    if request.user.is_authenticated:
        current_user = request.user
    # ----- Did they fill out the form
        if request.method == 'POST':
            pass_form =UpdatePasswordForm(request.POST, current_user)
            # -----  is the form valid
            if pass_form.is_valid():
                pass_form.save()
                messages.success(request, 'Your password has been fully updated ...')
                # login(request, current_user)
                return redirect('login')
            else:
                for error in list(pass_form.errors.values()):
                    messages.error(request,str(error))
                    return redirect('update_password')
        else:
            pass_form = UpdatePasswordForm(current_user)
            return render(request, "update_password.html", {'pass_form': pass_form})
    else:
        messages.success(request, ("You must be logged in to update password ..."))
        return redirect('login')

    
# ----- UserUpdate Info View ----- #
def update_info(request):
    if request.user.is_authenticated:
        current_user = Profile.objects.get(user__id=request.user.id)
        shipping_user, created = ShippingAddress.objects.get_or_create(user=request.user)
        # ----- Did they fill out the form
        if request.method == 'POST':
            info_form = UserInfoForm(request.POST or None, instance=current_user)
            shipping_form = ShippingForm(request.POST or None, instance=shipping_user)
            # -----  is the form valid
            if info_form.is_valid():
                info_form.save()
                shipping_form.save()
                messages.success(request, 'Your information has been fully updated ...')
                # login(request, current_user)
                return redirect('login')
            else:
                for error in list(info_form.errors.values()):
                    messages.error(request,str(error))
                for errors in shipping_form.errors.values():
                    messages.error(request, str(errors))
                return redirect('update_info')

        else:
            info_form = UserInfoForm(instance=current_user)
            shipping_form = ShippingForm(instance=shipping_user)
            return render(request, "update_info.html", {'info_form': info_form, 'shipping_form': shipping_form})
    else:
        messages.success(request, ("You must be logged in to update information ..."))
        return redirect('home')


# ----- Search for products ----- #
def search(request):
    if request.method == 'POST':
        searched = request.POST['searched']
        result = Product.objects.filter(Q(product_name__icontains = searched)| Q(description__icontains=searched) |Q(category__cat_name__icontains=searched))
        if not result.exists():
            messages.success(request,("No results found ...."))
            return redirect('search')
        else:
            return render(request, 'search.html', {'result': result, 'searched': searched})
    else:
        return render(request, 'search.html', {})
    
    