from django.db import models

# Create your models here.
class Todo(models.Model):
    PRIORITY_CHOICES = [
        ("low", "Low"),
        ("medium", "Medium"),
        ("high", "High"),
    ]
    
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("done", "Done"),
    ]
    
    task = models.CharField(max_length=250)
    note = models.CharField(blank=True, null=True)
    priority = models.CharField(
        max_length=10,
        choices=PRIORITY_CHOICES,
        default='low'
    )
    status = models.CharField(
        choices=STATUS_CHOICES,
        default='pending'
    )
    due_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    # class Meta:
    #     ordering = ['-id']
    