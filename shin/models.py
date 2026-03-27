from django.db import models
# Create your models here.
from django.contrib.auth.models import User


class Category(models.Model):
    name = models.CharField(max_length=100)
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    def _str_(self):
        return self.name

    class Meta:
        verbose_name_plural = 'Categories'


class Task(models.Model):

    PRIORITY_CHOICES = [
        ('low',      'Low'),
        ('medium',   'Medium'),
        ('high',     'High'),
        ('critical', 'Critical'),
    ]

    title    = models.CharField(max_length=255)
    is_done  = models.BooleanField(default=False)
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='medium')
    due_date = models.DateField(null=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    user     = models.ForeignKey(User, on_delete=models.CASCADE)
    created  = models.DateTimeField(auto_now_add=True)

    def _str_(self):
        return self.title

    class Meta:
        ordering = ['-created']

