from django.urls import path,re_path
from health_report import views

urlpatterns = [
    path('health_report/', views.health_report),
    path('health_reportview/',views.healthreportview),
    re_path('update/(?P<idd>\w+)',views.updatehealth_report),
    path('userheaithreport_view/',views.healthreportview_user),
    re_path('rep/(?P<idd>\w+)',views.reply),
    path('adminview/',views.healthadmin),
    path('replyuser/',views.userreply),
    re_path('remo/(?P<idd>\w+)',views.remove),
    re_path('remo1/(?P<idd>\w+)',views.remove1),

]

