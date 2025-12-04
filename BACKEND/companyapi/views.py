from django.shortcuts import render
from rest_framework import viewsets
from BACKEND.companyapi.models import company
from BACKEND.core.serializers import companySerializer

# Create your views here.
class comapanyViewSet(viewsets.ModelViewSet):
    queryset = company.objects.all()
    serializer_class = companySerializer
