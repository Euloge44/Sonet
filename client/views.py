from django.contrib.auth.decorators import login_required
from django.shortcuts import render


@login_required
def explorer(request):
    return render(request, 'client/explorer.html')


@login_required
def orders_history(request):
    return render(request, 'client/orders_history.html')
