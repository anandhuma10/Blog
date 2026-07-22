from django.db import models
from ckeditor.fields import RichTextField

# Create your models here.
class Blog(models.Model):
    name = models.CharField(max_length=100)
    title = models.CharField(max_length=100)
    id = models.AutoField(primary_key=True)
    shortdesc = models.CharField(max_length=200)
    content = RichTextField()
    thumbnail = models.ImageField(upload_to='blogimage', default="")
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.title

class Comment(models.Model):
    name = models.CharField(max_length=100)
    blogparent = models.ForeignKey(Blog, on_delete=models.CASCADE)
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return self.name

class reply(models.Model):
    name = models.CharField(max_length=100)
    commentparent = models.ForeignKey(Comment, on_delete=models.CASCADE)
    reply = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return self.name
    
