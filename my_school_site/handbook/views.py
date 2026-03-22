from django.shortcuts import render

def home(request):
    return render(request, 'handbook/index.html')

def math_page(request):
    return render(request, 'handbook/math.html')

def russian_page(request):
    return render(request, 'handbook/russian.html')

def phys_page(request):
    return render(request, 'handbook/phys.html')

def chem_page(request):
    return render(request, 'handbook/chem.html')


