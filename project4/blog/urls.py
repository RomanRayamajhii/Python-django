from django.urls import path
from blog import views

urlpatterns=[
    path("",views.home,name="home"),
    path("home_details",views.home_details,name="home_details"),
]