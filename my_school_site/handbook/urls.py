from django.urls import path
from . import views

urlpatterns = [ 
    path('', views.home, name='home'),
    path('math/', views.math_page, name='math'),
    path('russian/', views.russian_page, name='russian'),
    path('phys/', views.phys_page, name='phys'),   # Новая строка
    path('chem/', views.chem_page, name='chem'),   # Новая строка
]