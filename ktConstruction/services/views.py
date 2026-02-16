from django.shortcuts import render, get_object_or_404
from .models import *



def service_for_cat(request,id):

    categorie = get_object_or_404(Category, pk=id)

    services = Service.objects.filter(category=categorie)

    
    context = {
        'title': categorie.name_cat + '| KTC',
        "selected_tab": "service",
        "selected_tab": categorie.name_cat,
        'category': categorie,
        'services': services
    }
    return render(request ,'services/services.html' ,context)

def realisations(request):
    realisations=Realisation.objects.all()

    context={
        'realisations':realisations,
        'title':'realisation|KTC',
        "selected_tab": 'realisation',
    }
    return render(request,"services/realisation.html",context)
