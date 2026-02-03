from django.shortcuts import render,HttpResponseRedirect
from  medical_expert.models import  MedicalExpert
from  login.models import Login
# Create your views here.
def medical_expert(request):
    if request.method == 'POST':
        obj=MedicalExpert()
        obj.name = request.POST.get('name')
        obj.username = request.POST.get('username')
        obj.phonenumber = request.POST.get('phonenumber')
        obj.password = request.POST.get('password')
        obj.status='pending'
        obj.save()

        ob = Login()
        ob.username = obj.username
        ob.password = obj.password
        ob.type = 'medical_expert'
        ob.u_id = obj.medical_expert_id
        ob.save()
        return HttpResponseRedirect('/login/login/')
    return render(request,'medical_expert/medical_expert.html')

def medical_expertview(request):
    ob=MedicalExpert.objects.all()
    context ={
      'tt':ob
    }
    return render(request,'medical_expert/medical_expertview.html',context)

def accept(request,idd):
    obj = MedicalExpert.objects.get(medical_expert_id=idd)
    obj.status = 'accept'
    obj.save()
    return  medical_expertview(request)

def reject(request,idd):
    obj=MedicalExpert.objects.get(medical_expert_id=idd)
    obj.status='reject'
    obj.delete()
    obb = Login.objects.filter(type='medical_expert', u_id=idd)
    obb.delete()
    return  medical_expertview(request)

