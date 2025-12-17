from django.contrib import admin
from django.urls import path
from myblog import views

urlpatterns = [
    path("logout/",views.logout,name='logout'),
    path("football/",views.football,name='football'),
    path("crickets/",views.crickets,name='crickets')

]
