from django.db import models

# Create your models here.

class Information(models.Model):
    titre = models.CharField(max_length=255)
    content =models.TextField()
    source_url =models.URLField(unique=True)
    category =models.CharField(max_length=100)
    create_at=models.DateTimeField(auto_now_add=True)
    published=models.BooleanField(default=False)

