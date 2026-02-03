from user import views
from django.urls import path

urlpatterns=[
    # path('reply/<int:idd>', views.reply),
    path('user_register/', views.user_register),
    path('user_registerview/',views.user_registerview),
    # path('reject1/<int:idd>',views.reject1,name='reject1'),
    path('accept1/<int:idd>',views.accept1,name='accept1'),
    path('view_user/', views.user_view),

]