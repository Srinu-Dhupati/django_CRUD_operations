from django.shortcuts import render,redirect
from CRUD.models import Student
# Create your views here.
def Adding(request):
    if request.method=="POST":
        id=request.POST.get('id')
        name=request.POST.get('name')
        address=request.POST.get('address')
        Student.objects.create(id=id,name=name,address=address)
        return redirect('display')
    return render(request,'index.html')

def update(request):
    if request.method=='POST':
        id=request.POST.get('id')
        name=request.POST.get('name')
        address=request.POST.get('address')
        Student.objects.filter(id=id).update(
        name=name,
        address=address
        )
        return redirect('display')
    return render(request,'update.html')

def delete(request):
    data=request.POST
    id=data.get('id')
    studata=Student.objects.get(id=id)
    studata.delete()
    return redirect('display')

