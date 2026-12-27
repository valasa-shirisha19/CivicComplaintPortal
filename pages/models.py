from django.conf import settings
from django.db import models


class Complaint(models.Model):
    CATEGORY_CHOICES = [
        ('ROAD', 'Road Problems'),
        ('GARBAGE', 'Garbage Issues'),
        ('LIGHT', 'Street Lights'),
        ('WATER', 'Water Supply'),
        ('OTHER', 'Other'),
    ]
    STATUS_CHOICES = [
        ('SUBMITTED', 'Submitted'),
        ('IN_PROGRESS', 'In Progress'),
        ('RESOLVED', 'Resolved'),
        ('REJECTED', 'Rejected'),
    ]

    citizen = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='complaints')
    title = models.CharField(max_length=150)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    location = models.CharField(max_length=255)
    description = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='SUBMITTED')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.id} - {self.title}"
