
from django.contrib import admin
from django.urls import path
from jobProject.views import *


urlpatterns = [

    path('home/', homePage, name='home'),
    path('login/', Login, name='login'),
    path('register/', Register, name='register'),
    path('UserProfile/', UserProfile, name='UserProfile'),
    path('LogOut/', LogOut, name='LogOut'),
    path('ChangePassword/', ChangePassword, name='ChangePassword'),
    path('JobAdd/', JobAdd, name='JobAdd'),
    path('Joblist/', Joblist, name='Joblist'),
    path('JobApply/', JobApply, name='JobApply'),
    path('SubjectList/', SubjectList, name='SubjectList'),
]
