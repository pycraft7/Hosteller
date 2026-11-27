from django.db import models
from django.contrib.auth.models import User


class UserProfile(models.Model):
    WING_CHOICES = [
        ('boys', 'Boys Wing'),
        ('girls', 'Girls Wing'),
        ('other', 'Other'),
    ]

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    phone = models.CharField(max_length=15, blank=True, default='')
    student_id = models.CharField(max_length=50, blank=True, default='')
    college = models.CharField(max_length=120, blank=True, default='')
    wing = models.CharField(max_length=20, choices=WING_CHOICES, default='boys')
    room_number = models.CharField(max_length=30, blank=True, default='')
    guardian_name = models.CharField(max_length=100, blank=True, default='')
    guardian_phone = models.CharField(max_length=15, blank=True, default='')
    home_address = models.CharField(max_length=150, blank=True, default='')

    def __str__(self):
        return self.user.username
