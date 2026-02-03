from medical_expert import views
from django.urls import path

urlpatterns=[
    # path('reply/<int:idd>', views.reply),
    path('medical_expert/', views.medical_expert),
    path('medical_expertview/',views.medical_expertview),
    path('reject/<int:idd>',views.reject,name='reject'),
    path('accept/<int:idd>',views.accept,name='accept'),

]