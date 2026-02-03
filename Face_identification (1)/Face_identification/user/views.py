from django.core.files.storage import FileSystemStorage
from django.shortcuts import render,HttpResponseRedirect
from  user.models import User
from  login.models import Login


# Create your views here.
def user_register(request):
    if request.method == 'POST':
        obj=User()
        obj.name = request.POST.get('name')
        obj.status='pending'
        obj.username = request.POST.get('username')
        obj.phonenumber = request.POST.get('phonenumber')
        obj.password = request.POST.get('password')
        my_file = request.FILES['file']
        fs = FileSystemStorage()
        fs.save(my_file.name, my_file)
        obj.file = my_file.name
        obj.save()



        ob = Login()
        ob.username = obj.username
        ob.password = obj.password
        ob.type = 'user'
        ob.u_id = obj.user_id
        ob.save()
        return HttpResponseRedirect('/login/login/')
    return render(request,'user/user_register.html')


def user_registerview(request):
    obj=User.objects.all()
    context ={

        'tt':obj
    }
    return render(request,'user/user_registerview.html',context)


def user_view(request):
    ss = request.session['u_id']
    obj=User.objects.filter(user_id=ss)
    context ={

        'tt':obj
    }
    return render(request,'user/user.html',context)

def accept1(request,idd):
    obj = User.objects.get(user_id=idd)
    obj.status = 'accept'
    obj.save()
    return user_registerview(request)

# def reject1(request,idd):
#     obj=User.objects.get(user_id=idd)
#     obj.status='reject'
#     obj.delete()
#
#     obb = Login.objects.filter(type='user', u_id=idd)
#     obb.delete()
#     return user_registerview(request)

