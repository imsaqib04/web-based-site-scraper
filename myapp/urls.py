from django.contrib import admin
from django.urls import path
from .views import scrape,clear

urlpatterns = [
    # path("",home, name="home"),
    path("",scrape,name="scrape"),
    path("delete/", clear, name="clear"),

]