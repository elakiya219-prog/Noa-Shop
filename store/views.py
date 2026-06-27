from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .models import Product
from django.db.models import Count


def home(request):
    return render(request, 'home.html')


from .models import Product

def products(request):

    products = Product.objects.all()

    search = request.GET.get('search')

    if search:

        products = products.filter(name__icontains=search)

    return render(
        request,
        'products.html',
        {
            'products': products
        }
    )


def product_detail(request, id):
    product = Product.objects.get(id=id)

    return render(
        request,
        'product_detail.html',
        {'product': product}
    )


@login_required(login_url='/accounts/login/')
@login_required(login_url='/accounts/login/')
def cart(request):

    cart = request.session.get('cart', [])

    products = Product.objects.filter(id__in=cart)

    total = sum(product.price for product in products)

    return render(
        request,
        'cart.html',
        {
            'products': products,
            'total': total
        }
    )
def add_to_cart(request, id):

    cart = request.session.get('cart', [])

    cart.append(id)

    request.session['cart'] = cart

    return redirect('/cart/')
def remove_from_cart(request, id):

    cart = request.session.get('cart', [])

    if id in cart:
        cart.remove(id)

    request.session['cart'] = cart

    return redirect('/cart/')
def get_cart_count(request):

    cart = request.session.get('cart', [])

    return {
        'cart_count': len(cart)
    }
@login_required(login_url='/accounts/login/')
def checkout(request):

    cart = request.session.get('cart', [])

    products = Product.objects.filter(id__in=cart)

    total = sum(product.price for product in products)

    return render(
        request,
        'checkout.html',
        {
            'products': products,
            'total': total
        }
    )
@login_required(login_url='/accounts/login/')
def place_order(request):

    request.session['cart'] = []

    return render(request, 'order_success.html')