import uuid
from django.db import models
from django.contrib.auth.models import User

class Household(models.Model):
    name = models.CharField(max_length=100)
    invite_code = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    members = models.ManyToManyField(User, related_name="households")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class GeoTask(models.Model):
    STATUS_CHOICES = [
        ("ACTIVE", "Active"),
        ("TRIGGERED", "Alarm Triggered"),
        ("COMPLETED", "Completed"),
    ]

    title = models.CharField(max_length=200)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name="created_tasks")
    assigned_to = models.ForeignKey(User, on_delete=models.CASCADE, related_name="assigned_tasks")
    household = models.ForeignKey(Household, on_delete=models.SET_NULL, null=True, blank=True)

    place_name = models.CharField(max_length=150)
    latitude = models.FloatField()
    longitude = models.FloatField()
    radius_meters = models.PositiveIntegerField(default=200)

    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default="ACTIVE")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} @ {self.place_name}"
