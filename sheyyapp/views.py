from django.shortcuts import render
from .models import EmpDetails
# Create your views here.

def home(request):
    data = EmpDetails.objects.all()
    return render(request,'home.html',{ 'datas':data})