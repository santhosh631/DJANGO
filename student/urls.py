from django.urls import path
from . import views
urlpatterns = [
    path('student/', views.student, name='student'),
    path('student/details/', views.student_details, name='student_details'),
    path('student/profile/', views.student_profile, name='student_profile'),
    path('student/json/',views.student_json,name='student_json'),
    path('student/home/',views.student_home,name='student_home')
]