from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request,'temp/home.html')
def user(request):
    return render(request,'temp/user.html')
def medical(request):
    return render(request,'temp/medical_expert.html')
def admin(request):
    return render(request,'temp/admin.html')
