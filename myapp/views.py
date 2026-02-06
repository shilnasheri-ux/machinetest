from django.shortcuts import render,redirect
from.models import employee
from .models import *
from django.db.models import Q
from django.http import HttpResponse

# Create your views here.

def employee_create(request):
    if request.method=="POST":
        name1=request.POST.get('name')
        employee_ID1=request.POST.get('employee_ID')
        salary1=request.POST.get('salary')
        status1=request.POST.get('status')
        department1=request.POST.get('department')
        employee.objects.create(name=name1,employee_ID=employee_ID1,salary=salary1,status=status1,department=department1)
        return redirect('readd')
    return render(request,"create.html")
        
def read(request):
    data=employee.objects.all()
    return render(request,"read.html",{'data1':data})


def e_update(request,id):
    userr=employee.objects.get(id=id)
    if request.method=="POST":
        name1=request.POST.get('name')
        employee_ID1=request.POST.get('employee_ID')
        salary1=request.POST.get('salary')
        status1=request.POST.get('status')
        department1=request.POST.get('department')
        userr.name=name1
        userr.employee_ID=employee_ID1
        userr.salary=salary1
        userr.status=status1
        userr.department=department1
        userr.save()
        return redirect('readd')
    return render(request,"update.html",{'data':userr})



def delete(request,id):
    user=employee.objects.get(id=id)
    user.delete()
    return redirect('readd')

def search(request):
    data=employee.objects.all()
    userr=data
    if request.method=='POST':
        srch=request.POST['searchss']
        userr=employee.objects.filter(Q(name__icontains=srch))
    return render(request,"read.html",{'data1':data,'data1':userr})


