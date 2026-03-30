from django.shortcuts import render, redirect, get_object_or_404
from .models import Product

# READ (list)
def product_list(request):
    products = Product.objects.all()
    return render(request, 'product_list.html', {'products': products})


# CREATE (add)
def add_product(request):
    if request.method == "POST":
        name = request.POST.get('name')
        price = request.POST.get('price')
        image = request.FILES.get('image')

        Product.objects.create(name=name, price=price, image=image)
        return redirect('product_list')

    return render(request, 'add_product.html')


# UPDATE
def update_product(request, id):
    product = get_object_or_404(Product, id=id)

    if request.method == "POST":
        product.name = request.POST.get('name')
        product.price = request.POST.get('price')

        if request.FILES.get('image'):
            product.image = request.FILES.get('image')

        product.save()
        return redirect('product_list')

    return render(request, 'update_product.html', {'product': product})


# DELETE
def delete_product(request, id):
    product = get_object_or_404(Product, id=id)
    product.delete()
    return redirect('product_list')
# SESSION + COOKIE

def set_data(request):
    if request.method == "POST":
        name = request.POST.get('name')

        # session
        request.session['username'] = name

        # response with cookie
        response = redirect('get_data')
        response.set_cookie('username', name)

        return response

    return render(request, 'set_data.html')


def get_data(request):
    session_name = request.session.get('username')
    cookie_name = request.COOKIES.get('username')

    return render(request, 'get_data.html', {
        'session_name': session_name,
        'cookie_name': cookie_name
    })
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout

# REGISTER
def register(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        User.objects.create_user(username=username, password=password)
        return redirect('login')

    return render(request, 'register.html')


# LOGIN
def user_login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')

    return render(request, 'login.html')


# LOGOUT
def user_logout(request):
    logout(request)
    return redirect('login')


# HOME PAGE
def home(request):
    return render(request, 'home.html')