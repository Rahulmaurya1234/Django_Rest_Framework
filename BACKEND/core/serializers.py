from rest_framework import serializers
from BACKEND.companyapi.models import company

class companySerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = company
        fields = '__all__'  