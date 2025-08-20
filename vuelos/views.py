from django.views.generic import TemplateView, ListView
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponseRedirect
from django.views import View
from django import forms
from django.core.exceptions import ValidationError
from django.urls import reverse
from .models import Vuelos
from django.contrib import messages
from django.db.models import Avg


class VueloForm(forms.ModelForm):
    class Meta:
        model = Vuelos
        fields = ['name', 'type', 'price']
        widgets = {
            'type': forms.Select(choices=Vuelos.Types)
        }

def index(request):
    return render(request, 'index.html')


def register_vuelo(request):
    if request.method == 'POST':
        form = VueloForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Vuelo registrado exitosamente.')
            return redirect('listar_vuelos')
    else:
        form = VueloForm()
    return render(request, 'register_vuelo.html', {'form': form})

def listar_vuelos(request):
    vuelos = Vuelos.objects.all().order_by('price')
    return render(request, 'listar_vuelos.html', {'vuelos': vuelos})

def estadisitcas_vuelos(request):
    total_nacional = Vuelos.objects.filter(type=Vuelos.Nacional).count()
    total_internacional = Vuelos.objects.filter(type=Vuelos.Internacional).count()
    promedio_precio_nacional = Vuelos.objects.filter(type=Vuelos.Nacional).aggregate(Avg('price'))['price__avg']
    return render(request, 'estadisticas_vuelos.html', {
        'total_nacional': total_nacional,
        'total_internacional': total_internacional,
        'promedio_precio_nacional': promedio_precio_nacional
    })