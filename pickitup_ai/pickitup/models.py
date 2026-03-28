from django.db import models

class Issue(models.Model):
    ISSUE_TYPES = [
        ('Pothole', 'Pothole'),
        ('Garbage', 'Garbage'),
        ('Streetlight', 'Streetlight'),
        ('Graffiti', 'Graffiti'),
        ('Sidewalk', 'Sidewalk'),
        ('Other', 'Other'),
    ]
    
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('In Progress', 'In Progress'),
        ('Resolved', 'Resolved'),
    ]
    
    issue_type = models.CharField(max_length=20, choices=ISSUE_TYPES)
    description = models.TextField()
    location = models.CharField(max_length=255)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.issue_type} - {self.location}"