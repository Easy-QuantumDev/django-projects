from django.shortcuts import render,redirect
from django.contrib.auth import login 
from django.contrib.auth.forms import AuthenticationForm
from .forms import RegisterForm
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required

def registration(req):
    if req.method =='POST':
        form = RegisterForm(req.POST)
        if form.is_valid():
            user = form.save()
            login(req,user)
            return redirect('tickets:home')
    else:
        form = RegisterForm()
    return render(req,'registrate.html',{"form":form})  



def loggin(req):

    if req.method =='POST':
        form = AuthenticationForm(req,data=req.POST)
        if form.is_valid():
            user = form.get_user()
            login(req,user)
            return redirect("tickets:home")
    
    else:
    
        form = AuthenticationForm()
    
    return render(req,'login.html',{'form':form})        

@login_required(login_url='accounts:login')
def logout_view(req):
    if req.method == 'POST':
        logout(req)
        return redirect('accounts:login')

    return redirect('tickets:home')
      

# Create your views here.
