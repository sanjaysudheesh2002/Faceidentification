from django.urls import  path
from temp import  views

urlpatterns =[
    path('home/',views.home),
    path('admin/',views.admin),
    path('user/',views.user),
    path('medical_expert/',views.medical),
]