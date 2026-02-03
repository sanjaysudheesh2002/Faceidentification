"""Face_identification URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from  django.conf.urls import  include
from  temp import  views
from facerecog import views as face
from  emotion import  views as emo

urlpatterns = [
    path('admin/', admin.site.urls),
    path('medical_expert/',include('medical_expert.url')),
    path('user/',include('user.url')),
    path('temp/',include('temp.url')),
    path('health_report/',include('health_report.url')),
    path('login/',include('login.url')),
    path('face/',face.callbat),
    path('emotion/',emo.callbat),
    path('',views.home)
]
