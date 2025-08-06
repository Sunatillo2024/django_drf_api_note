from django.db import models
from django.core.validators import MaxLengthValidator

# models.py
from django.db import models


class Note(models.Model):
    title = models.CharField(max_length=200, verbose_name='Title')
    content = models.TextField(verbose_name='Content')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        """Return first 50 chars of title with ellipsis if longer"""
        if len(self.title) > 50:
            return f"{self.title[:47]}..."
        return self.title

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Note'
        verbose_name_plural = 'Notes'  # This slicing can return a tuple in some cases
