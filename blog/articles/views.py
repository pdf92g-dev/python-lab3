from django.shortcuts import render
from .models import Article

def archive(request):
    """Отображение всех статей"""
    posts = Article.objects.all()
    return render(request, 'archive.html', {'posts': posts})