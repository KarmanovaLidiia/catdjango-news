from django.db import models
from django.utils import timezone

class NewsPost(models.Model):
    title = models.CharField('Название новости', max_length=100)
    short_description = models.CharField('Краткое описание новости', max_length=255, blank=True)
    text = models.TextField('Новость')
    pub_date = models.DateTimeField('Дата публикации', default=timezone.now)
    author_name = models.CharField('Имя автора', max_length=150)  # ← новое поле по ДЗ

    class Meta:
        verbose_name = 'Новость'
        verbose_name_plural = 'Новости'
        ordering = ['-pub_date']

    def __str__(self):
        return self.title
