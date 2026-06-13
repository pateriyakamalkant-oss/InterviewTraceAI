from django.db import models

class Session(models.Model):
    website = models.CharField(max_length=255)
    category = models.CharField(max_length=50)
    duration = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.website