from django.contrib.auth.models import User
from django.db import models
from autoslug import AutoSlugField
from django.conf import settings

# Create your models here.
class Projects(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    link = models.URLField()
    slug = AutoSlugField(populate_from='title', unique_with='user')
    date_created = models.DateTimeField(auto_now_add=True)


    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['user', 'title'], name='unique_project_title_per_user')
        ]

    def __str__(self):
        return self.title