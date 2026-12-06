from django.shortcuts import render,redirect
from .models import *
from .forms import *
# Create your views here.
def show(request):
    if request.method=='POST':
        form=UserForm(request.POST)
        if form.is_valid():
            form.save()
        return redirect('show')
    form=UserForm()
    return render(request,'home/add.html',{'form':form})
