from django.http import HttpResponse
from django.http import JsonResponse
from django.shortcuts import render
def student(request):
    return HttpResponse("This is Student")
def student_details(request):
    return HttpResponse("Student Details Page")
def student_profile(request):
    return HttpResponse("Student Profile Page")
def student_json(request):
    return JsonResponse({"name": "bunny"})
def student_home(request):
    return render(request,'student_home.html')
