from django.shortcuts import render, HttpResponseRedirect
from health_report.models import HealthReport
from django.core.files.storage import FileSystemStorage
import datetime



# Create your views here.
def health_report(request):

    ss=request.session['u_id']
    if request.method == 'POST':
        obj=HealthReport()
        obj.name=request.POST.get('name')
        obj.phonenumber=request.POST.get('phonenumber')
        obj.gender = request.POST.get('gender')
        obj.blood_pressure=request.POST.get('blood_pressure')
        obj.sugar_level=request.POST.get('sugar_level')
        obj.cholesterol_level=request.POST.get('cholesterol_level')
        obj.heart_rate=request.POST.get('heart_rate')
        obj.weight=request.POST.get('weight')
        obj.height=request.POST.get('height')
        obj.bmi=request.POST.get('bmi')
        my_file = request.FILES['file']
        fs = FileSystemStorage()
        fs.save(my_file.name, my_file)
        obj.file = my_file.name
        obj.date = datetime.datetime.today()
        obj.time=datetime.datetime.now()
        obj.user_id=ss
        obj.save()
        return HttpResponseRedirect('/temp/user')
    return render(request, 'health_report/health_report.html')

def healthreportview(request):

    ob=HealthReport.objects.all()
    context ={
      'tt':ob
    }
    return render(request,'health_report/healthreportview.html',context)


def healthreportview_user(request):
    ss=request.session['u_id']
    ob=HealthReport.objects.filter(user_id=ss)
    context={
        'tt':ob
    }
    return  render(request,'health_report/healthreport_viewuser.html',context)
def updatehealth_report(request,idd):
    obj = HealthReport.objects.get(health_report_id=idd)
    context = {


        'x': obj
    }
    ss = request.session['u_id']
    if request.method == "POST":
        obj = HealthReport.objects.get(health_report_id=idd)
        obj.name= request.POST.get('name')
        obj.gender = request.POST.get('gender')
        obj.phonenumber = request.POST.get('phonenumber')
        obj.blood_pressure = request.POST.get('blood_pressure')
        obj.sugar_level = request.POST.get('sugar_level')
        obj.cholesterol_level = request.POST.get('cholesterol_level')
        obj.heart_rate = request.POST.get('heart_rate')
        obj.weight = request.POST.get('weight')
        obj.height = request.POST.get('height')
        obj.bmi = request.POST.get('bmi')
        my_file = request.FILES['file']
        fs = FileSystemStorage()
        fs.save(my_file.name, my_file)
        obj.file = my_file.name
        obj.date = datetime.datetime.today()
        obj.time = datetime.datetime.now()
        obj.user_id = ss
        obj.save()
        return HttpResponseRedirect('/temp/user')
    return render(request,'health_report/updatehealth_report.html',context)

def reply(request,idd):

    if request.method == "POST":
        obj = HealthReport.objects.get(health_report_id=idd)
        obj.reply = request.POST.get('reply')
        obj.status = 'solved'
        obj.save()
        return healthreportview(request)
    return render(request,'health_report/healthreportreply.html')

def userreply(request):
    ss = request.session['u_id']
    ob = HealthReport.objects.filter(user_id=ss)
    context = {
        'x':ob
    }
    return render(request,'health_report/userreply.html',context)
def healthadmin(request):
    ob = HealthReport.objects.all()
    context = {
        'tt': ob
    }
    return  render(request,'health_report/healthreportviewadmin.html',context)
def remove(request,idd):
    ob =HealthReport(health_report_id=idd)
    ob .delete()
    return healthreportview(request)

def remove1(request,idd):
    ob =HealthReport(health_report_id=idd)
    ob .delete()
    return healthreportview_user(request)














































