from django.contrib import admin
from django.urls import path
from .views import home_view, search_contact_view

urlpatterns = [
    path('', home_view, name='home'),
    path('search/', search_contact_view, name='search'),
]
