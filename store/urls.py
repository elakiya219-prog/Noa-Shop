from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('products/', views.products, name='products'),
    path('product/<int:id>/', views.product_detail, name='product_detail'),
    path('cart/', views.cart, name='cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('add-to-cart/<int:id>/', views.add_to_cart, name='add_to_cart'),
    path('place-order/', views.place_order, name='place_order'),

    path(
        'remove-from-cart/<int:id>/',
        views.remove_from_cart,
        name='remove_from_cart'
    ),
    path('accounts/', include('django.contrib.auth.urls')),
    
]