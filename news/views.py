from django.shortcuts import render         # ← вот этого импорта не хватает
from .models import NewsPost                # или твой класс модели

def news_list(request):
    posts = NewsPost.objects.all()
    return render(request, 'news/news_list.html', {'posts': posts})
