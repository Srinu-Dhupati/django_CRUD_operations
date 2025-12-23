from django.shortcuts import render
from CRUD.models import Student
# Create your views here.
def CRUD(request):
        result=Student.objects.all()
        return render(request,'display.html',{'result1':result})