from django.db import models
from django.contrib.auth.models import User

class Event (models.Model):
    CATEGORY_CHOICES = [
        ('Tech', 'Technical Workshop'),
        ('Seminar', 'Seminar / Talk'),
        ('Cultural', 'Cultural'),
        ('Sports', 'Sports'),
    ]

    title = models.CharField(max_length=150)
    category = models.CharField (max_length=30, choices=CATEGORY CHOICES, default='Tech')
    description = models. TextField()
    date = models.DateField()
    venue = models.CharField(max_length=150)
    seats = models.PositiveIntegerField(default=50)
    created by = models. Foreignkey(User, on delete=models. SET_NULL, null=True, blank=True) 
    created at = models.DateTimeField(auto_now_add=True)

    def str (self):
        return f"{self.title} ({self,date))"

    @property
    def registered_count(self):
        return self.registrations.count()
    @property
    def seats-left(self):
        return max(self.seats - self.registered_count,0)