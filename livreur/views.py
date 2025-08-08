from django.contrib.auth.decorators import login_required
from django.shortcuts import render


@login_required
def deliveries(request):
    return render(request, 'livreur/deliveries.html')


@login_required
def history(request):
    return render(request, 'livreur/history.html')
