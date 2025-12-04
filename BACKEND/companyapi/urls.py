from django.contrib import admin
from django.urls import path,include
from BACKEND.companyapi.views import comapanyViewSet
from rest_framework import routers


routers = routers.DefaultRouter()
routers.register(r'companies',comapanyViewSet)

urlpatterns = [
    path('', include(routers.urls)),
]