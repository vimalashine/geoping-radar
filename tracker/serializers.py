from rest_framework import serializers
from .models import GeoTask

class GeoTaskSerializer(serializers.ModelSerializer):
    assigned_to_username = serializers.CharField(source='assigned_to.username', read_only=True)
    created_by_username = serializers.CharField(source='created_by.username', read_only=True)

    class Meta:
        model = GeoTask
        fields = [
            'id', 'title', 'place_name', 'latitude', 'longitude',
            'radius_meters', 'status', 'assigned_to',
            'assigned_to_username', 'created_by_username'
        ]
        read_only_fields = ['created_by']
