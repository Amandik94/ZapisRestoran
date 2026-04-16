from django.shortcuts import render, redirect, get_object_or_404
from .models import Table, Reservation, Images
from .forms import ReservationForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required

def hall(request):
    tables = Table.objects.all()
    return render(request, 'hall.html', {'tables': tables})

@login_required
def reserve(request, table_id):
    table = get_object_or_404(Table, id=table_id)
    if request.method == 'POST':
        form = ReservationForm(request.POST)
        if form.is_valid():
            reservation = form.save(commit=False)
            reservation.user = request.user
            reservation.table = table
            reservation.save()
            return redirect('hall')
    else:
        form = ReservationForm()
    return render(request, 'reserve.html', {'form': form, 'table': table})


def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            username = form.save()
            login(request, username)
            return redirect('hall')
    else:
        form = UserCreationForm()
    return render(request, 'signup.html', {'form': form})


def images(request):
    images = Images.objects.all()
    return render(request, 'images/images.html', {'images': images})