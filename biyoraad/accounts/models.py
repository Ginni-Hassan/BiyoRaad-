from django.contrib.auth.models import User
from django.db import models


class Profile(models.Model):
    REGION_CHOICES = [
        ('Maroodi Jeex', 'Maroodi Jeex'),
        ('Sahil', 'Sahil'),
        ('Togdheer', 'Togdheer'),
        ('Awdal', 'Awdal'),
        ('Sanaag', 'Sanaag'),
        ('Sool', 'Sool'),
    ]
    ROLE_CHOICES = [
        ('administrator', 'Administrator'),
        ('water_officer', 'Water Officer'),
        ('community_member', 'Community Member'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=20, blank=True)
    region = models.CharField(
        max_length=100,
        choices=REGION_CHOICES,
        default='Maroodi Jeex',
    )
    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default='community_member',
    )

    def __str__(self):
        return f'{self.user.username} ({self.get_role_display()})'
