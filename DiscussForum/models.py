from django.db import models
from django.contrib.auth.models import User
# Create your models here.


class Category(models.Model):

    category_name = models.CharField(max_length=50, default="Select a category")

    def __str__(self):
        return f"{self.category_name}"
    


class Post(models.Model):

    
    title = models.CharField(max_length=50)
    body = models.TextField(default="Enter content")
    date = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE, default=1)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='posts')
    views_count = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.title} by {self.author}"
    


class Comments(models.Model):
    comment = models.TextField(default="Enter your comment")
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    author = models.ForeignKey(User, on_delete=models.CASCADE, default=1)
    date = models.DateTimeField(auto_now_add=True)
    parent = models.ForeignKey('self', null=True, blank=True, on_delete=models.CASCADE, related_name='replies')
    comment_views = models.IntegerField(default=0)
    class Meta:
        verbose_name_plural = "Comments"
    
    def __str__(self):
        return f"{self.comment} by {self.author}"
    
