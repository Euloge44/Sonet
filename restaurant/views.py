from django.contrib.auth.decorators import login_required
from django.shortcuts import render


@login_required
def menu_manage(request):
    return render(request, 'restaurant/menu_manage.html')


@login_required
def orders_manage(request):
    return render(request, 'restaurant/orders_manage.html')
