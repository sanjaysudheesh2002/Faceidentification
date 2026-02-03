from django.shortcuts import render
from django.http import HttpResponseRedirect
from  login.models import Login

# Create your views here.
def login(request):
    # Create your views here.
    if request.method == "POST":
            username = request.POST.get('username')
            password = request.POST.get('password')
            obj = Login.objects.filter(username=username, password=password)
            tp = ""
            for ob in obj:
                tp = ob.type
                u_id = ob.u_id
                if tp == "admin":
                    request.session["u_id"] = u_id
                    return HttpResponseRedirect('/temp/admin/')
                elif tp == "user":
                    request.session["u_id"] = u_id
                    return HttpResponseRedirect('/temp/user/')
                elif tp == "medical_expert":
                    request.session["u_id"] = u_id
                    return HttpResponseRedirect('/temp/medical_expert/')
            else:
                objilist = "Incorrect username or password .....please try again...!"
                context = {
                    'msg': objilist,

                }
                return render(request, 'login/login.html', context)

    return render(request, 'login/login.html')

