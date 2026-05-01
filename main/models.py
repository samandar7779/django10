from django.db import models
from datetime import datetime


class Category(models.Model):
    name=models.CharField(max_length=110, unique=True)

    def __str__(self):
        return self.name

    def __repr__(self):
        return f"Pk: {self.pk}. Name: {self.name}"


class News(models.Model):

    title = models.CharField(max_length=255)
    text = models.TextField(blank=True, null=True)
    views = models.IntegerField(default=0)
    image = models.ImageField(upload_to='images/', null=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)


    def __str__(self):
        return self.title

    def __repr__(self):
        return f"Pk: {self.pk}. Name: {self.title}"