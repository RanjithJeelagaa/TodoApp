from django.db import models

# Create your models here.

#database design

class Todo(models.Model):
    #Task title
    title = models.CharField(max_length=200)
    #Task description
    description = models.TextField(blank=True)
    #Task completion status
    completed = models.BooleanField(default=False)
    #creation time
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title