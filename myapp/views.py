from django.shortcuts import render
from .models import *

def miniproject(request):
    return render(request,'home.html')

def login(request):
    return render(request,'login.html')

def register(request):
    return render(request,'register.html')

def admin_dashboard(request):
    return render(request,'admin_dashboard.html')

def faculty_dashboard(request):
    return render(request,'faculty_dashboard.html')

def student_dashboard(request):
    return render(request,'student_dashboard.html')

def course_list(request):
    courses=Course.objects.all()
    return render(request,'course_list.html',{'courses':courses})

def course_form(request):
    return render(request,'course_form.html')

def enrollment(request):
    return render(request,'enrollment.html')

def attendance(request):
    return render(request,'attendance.html')

def grades(request):
    return render(request,'grades.html')

# Create your views here.
