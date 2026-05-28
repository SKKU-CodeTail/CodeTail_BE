from django.http import HttpResponse
from django.shortcuts import render, redirect
from .models import Userdata

# Create your views here.
def login(request):
    '''if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        
        user = Userdata.objects.get(username = username)
        if user.password == password:
            request.session['username'] = user.username
            
            return redirect('curriculum:index')
        
        else:
            return redirect('common:login')'''

    message = request.GET.get('user_id')
    request.session['username'] = message
    print(str(message))
    return HttpResponse("")