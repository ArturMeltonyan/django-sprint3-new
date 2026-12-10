"""View-функции для отображения страниц приложения блога."""

from django.shortcuts import render, get_object_or_404
from django.http import Http404
from blog.models import Category
from blog.querysets import get_published_posts, get_category_posts

POSTS_PER_PAGE = 5


def index(request):
    """Отображает главную страницу со списком публикаций."""
    post = get_published_posts()
    context = {
        'post': post[:POSTS_PER_PAGE],
    }
    return render(request, 'blog/index.html', context)


def post_detail(request, post_id):
    """Отображает страницу с подробной информацией о публикации."""
    post = get_object_or_404(
        get_published_posts(),
        pk=post_id
    )

    context = {
        'post': post,
    }

    return render(request, 'blog/detail.html', context)


def category_posts(request, category_slug):
    """Отображает страницу с публикациями выбранной категории."""
    try:
        category = Category.objects.get(slug=category_slug)
    except Category.DoesNotExist as err:
        raise Http404('Категория не найдена') from err

    if not category.is_published:
        raise Http404('Категория не опубликована')

    post = get_category_posts(category)

    context = {
        'category': category,
        'post': post
    }
    return render(request, 'blog/category.html', context)
