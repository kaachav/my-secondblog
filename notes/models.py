from django.db import models

class Chapter(models.Model):
    name = models.CharField(max_length=100)
    color = models.CharField(max_length=7, default="#FFD700")  # HEX для цвета главы

    def __str__(self):
        return self.name

class Note(models.Model):
    chapter = models.ForeignKey(Chapter, on_delete=models.CASCADE, related_name='notes')
    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title



