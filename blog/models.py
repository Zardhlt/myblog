from django.db import models
from django.contrib.auth.models import User
# Create your models here.
from ckeditor_uploader.fields import RichTextUploadingField
from django.utils import timezone

class Article(models.Model):
    title = models.CharField(max_length=200, verbose_name="标题")
    # content = models.TextField(verbose_name="内容")
    content = RichTextUploadingField()  # 富文本
    created_at = models.DateTimeField(default=timezone.now, verbose_name="发布时间")
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    def __str__(self):
        return self.title
class Comment(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name='comments')
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comments')
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.author.username} - {self.content[:20]}'