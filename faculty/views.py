from django.http import HttpResponse
from django.shortcuts import render
def faculty(request):
    return HttpResponse("This is Faculty")
def faculty_details(request):
    return HttpResponse("Faculty Details Page")
def faculty_profile(request):
    return HttpResponse("Faculty Profile Page")
def faculty(request,id):
    return HttpResponse(f'faaculty id :{id}')
def faculty_home(request):
    return render(request,'faculty_home.html')