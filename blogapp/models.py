from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Blog(models.Model):
    title = models.CharField(max_length=50, null=True)
    content = models.TextField(null=True)
    image = models.ImageField(upload_to='blog_images/', null=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE, null=True)
    approved = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
    

EMOJI_CHOICES = [
    ('😊', 'Smile'),
    ('😂', 'Laugh'),
    ('❤️', 'Love'),
    ('👍', 'Thumbs Up'),
    ('😡', 'Angry'),
]

class Reaction(models.Model):
    blog = models.ForeignKey(Blog, on_delete=models.CASCADE, related_name='reactions')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    emoji = models.CharField(max_length=2, choices=EMOJI_CHOICES)

class Comment(models.Model):
    blog = models.ForeignKey(Blog, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)