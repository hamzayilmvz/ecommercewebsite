from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import Product, CartItem
from django.shortcuts import get_object_or_404
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import logout


def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Hesap başarıyla oluşturuldu! Giriş yapabilirsiniz.")
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'shop/register.html', {'form': form})

def product_list(request):
    products = Product.objects.all()#veritabanındaki tüm ürünleri alır
    return render(request, 'shop/product_list.html', {'products': products})

@login_required
def add_to_cart(request, product_id):
    product=Product.objects.get(id=product_id)
    cart_item, created=CartItem.objects.get_or_create(user=request.user, product=product)
    if not created:
        cart_item.quantity += 1
        cart_item.save()

    messages.success(request, f"{product.name} sepete eklendi.")
    return redirect('product_list')

@login_required
def view_cart(request):
    cart_items=CartItem.objects.filter(user=request.user)
    total_price=sum(item.product.price * item.quantity for item in cart_items)

    return render(request,'shop/cart.html',{
        'cart_items': cart_items,
        'total_price': total_price
    })

def remove_from_cart(request, item_id):
    cart_item=get_object_or_404(CartItem, id=item_id, user=request.user)
    cart_item.delete()

    messages.success(request, f"{cart_item.product.name} sepetten çıkarıldı.")
    return redirect('view_cart')    

@login_required
def increase_quantity(request, item_id):
    cart_item=get_object_or_404(CartItem, id=item_id, user=request.user)
    cart_item.quantity += 1
    cart_item.save()
    return redirect('view_cart')

@login_required
def decrease_quantity(request, item_id):
    cart_item=get_object_or_404(CartItem, id=item_id, user=request.user)
    if cart_item.quantity > 1:
        cart_item.quantity -= 1
        cart_item.save()
    else:
        cart_item.delete()
    return redirect('view_cart')

@login_required
def checkout(request):
    cart_items=CartItem.objects.filter(user=request.user)
    if not cart_items:
        messages.info(request, "Sepetiniz boş, ödeme yapamazsınız.")
        return redirect('product_list')

    total_price = sum(item.product.price * item.quantity for item in cart_items)

    if request.method == 'POST':
        cart_items.delete()  
        messages.success(request, f"Ödeme başarılı! Toplam tutar: ${total_price}")
        return redirect('product_list')

    return render(request, 'shop/checkout.html', {
        'cart_items': cart_items,
        'total_price': total_price
    })

@login_required
def custom_logout(request):
    logout(request)  
    messages.success(request, "Başarıyla çıkış yaptınız 👋")  
    return redirect('product_list') 

