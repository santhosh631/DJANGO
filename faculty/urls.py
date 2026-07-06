from django.urls import path
from . import views
urlpatterns = [
    path('faculty/', views.faculty, name='faculty'),
    path('faculty/details/', views.faculty_details, name='faculty_details'),
    path('faculty/profile/', views.faculty_profile, name='faculty_profile'),
    path('faculty/<int:id>/',views.faculty,name='faculty'),
    path('faculty/home/',views.faculty_home,name='faculty_home')
]