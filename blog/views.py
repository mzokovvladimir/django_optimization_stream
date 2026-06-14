from django.shortcuts import render
from django.db.models import Count
from .models import Post


def slow_post_list(request):
    # Абсолютно неоптимізований запит
    posts = Post.objects.all()

    # Передаємо в шаблон, де будемо викликати зв'язані об'єкти в циклі
    return render(request, 'blog/post_list.html', {'posts': posts})


def fast_post_list(request):
    # Оптимізований запит:
    # 1. select_related для ForeignKey та OneToOne (SQL JOIN)
    # 2. prefetch_related for ManyToMany (Окремий швидкий запит з IN)
    # 3. annotate для підрахунку коментарів замість .count() у циклі шаблону
    posts = Post.objects.select_related('author', 'author__profile') \
        .prefetch_related('tags') \
        .annotate(comments_count=Count('comments')) \
        .all()

    return render(request, 'blog/post_list_fast.html', {'posts': posts})
