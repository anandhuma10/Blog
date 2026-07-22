from xml.etree.ElementTree import Comment

from django.contrib import admin
from . models import Blog, reply, Comment
# Register your models here.

admin.site.register(Blog)
admin.site.register(Comment)
admin.site.register(reply)
    