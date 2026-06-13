from django.urls import path,include
from . import views

urlpatterns=[

path('',views.miniproject,name='home'),

path('login/',views.login,name='login'),

path('register/',views.register,name='register'),

path('admin_dashboard/',views.admin_dashboard,name='admin_dashboard'),

path('faculty_dashboard/',views.faculty_dashboard,name='faculty_dashboard'),

path('student_dashboard/',views.student_dashboard,name='student_dashboard'),

path('course_list/',views.course_list,name='course_list'),

path('course_form/',views.course_form,name='course_form'),

path('enrollment/',views.enrollment,name='enrollment'),

path('attendance/',views.attendance,name='attendance'),

path('grades/',views.grades,name='grades'),

]