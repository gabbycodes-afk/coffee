from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.models import User, auth
from .models import Menu, Users, Image

def index(request):
    menu1 = Menu()
    menu1.img = 'hot-beverages.png'
    menu1.name = 'Hot Beverages'
    menu1.desc = 'Experience the warmth of our expertly crafted hot beverages, from rich espressos to creamy lattes, perfect for any time of day.'

    menu2 = Menu()
    menu2.img = 'cold-beverages.png'
    menu2.name = 'Cold Beverages'
    menu2.desc = 'Refresh yourself with our invigorating cold beverages, featuring iced coffees, chilled teas, and frosty smoothies that delight your taste buds.'

    menu3 = Menu()
    menu3.img = 'refreshment.png'
    menu3.name = 'Refreshment'
    menu3.desc = 'Indulge in our selection of light refreshments, from delectable pastries to savory snacks, perfectly paired with your favorite drink.'

    menu4 = Menu()
    menu4.img = 'special-combo.png'
    menu4.name = 'Special Combo'
    menu4.desc = 'Try our special combo, a perfect blend of our signature drinks and delicious treats, designed to satisfy your cravings.'

    menu5 = Menu()
    menu5.img = 'desserts.png'
    menu5.name = 'Desserts'
    menu5.desc = 'Savor the sweetness of our delightful desserts, crafted to provide a perfect ending to your coffee experience.'

    menu6 = Menu()
    menu6.img = 'burger-frenchfries.png'
    menu6.name = 'Burger & French Fries'
    menu6.desc = 'Enjoy a hearty meal with our delicious burgers and crispy french fries, perfect for a satisfying snack or light lunch.'

    menus = [menu1, menu2, menu3, menu4, menu5, menu6]

    user1 = Users()
    user1.img = 'user-1.jpg'
    user1.name = 'Sarah Johnson'
    user1.desc = 'Loved the French roast. Perfectly balanced and rich. Will order again!'

    user2 = Users()
    user2.img = 'user-2.jpg'
    user2.name = 'James Wilson'
    user2.desc = 'Great expresso blend! Smooth and bold flavor. Fast shipping too!'

    user3 = Users()
    user3.img = 'user-3.jpg'
    user3.name = 'Michael Brown'
    user3.desc = 'Fantastic mocha flavor. Fresh and aromatic. Quick shipping!'

    user4 = Users()
    user4.img = 'user-4.jpg'
    user4.name = 'Emily Harris'
    user4.desc = 'Excellent quality! Fresh beans and quick delivery. Highly recommended.'

    user5 = Users()
    user5.img = 'user-5.jpg'
    user5.name = 'Anthony Thompson'
    user5.desc = 'Best decaf I\'ve tried! Smooth and flavorful. Arrived properly.'

    users = [user1, user2, user3, user4, user5]

    img1 = Image()
    img1.img = 'gallery-1.jpg'

    img2 = Image()
    img2.img = 'gallery-2.jpg'

    img3 = Image()
    img3.img = 'gallery-3.jpg'

    img4 = Image()
    img4.img = 'gallery-4.jpg'

    img5 = Image()
    img5.img = 'gallery-5.jpg'

    img6 = Image()
    img6.img = 'gallery-6.jpg'

    imgs = [img1, img2, img3, img4, img5, img6]
    return render(request, 'index.html', {'menus': menus, 'users': users, 'imgs': imgs})

def register(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        username = request.POST.get('username')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        email = request.POST.get('email')

        if password1 == password2:
            if User.objects.filter(username=username).exists():
                messages.info(request, 'Username Taken')
                return redirect('register')
            elif User.objects.filter(email=email).exists():
                messages.info(request, 'Email Taken')
                return redirect('register')
            else:
                user = User.objects.create_user(username=username, password=password1, email=email, first_name=first_name, last_name=last_name)
                user.save()
                return redirect('index')
        else:
            messages.info(request, 'Password Not Matching')
            return redirect('register')
        return redirect('index')
    return render(request, 'register.html')    
# Create your views here.
