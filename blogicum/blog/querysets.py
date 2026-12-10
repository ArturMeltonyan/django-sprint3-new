"""Файл с функциями фильтрации."""

from django.utils import timezone
from blog.models import Post


def published_posts(posts):
    """Фильтрует публикации по условиям публикации."""
    return posts.filter(
        is_published=True,
        pub_date__lte=timezone.now(),
        category__is_published=True
    )


def get_published_posts():
    """Получает все публикации, затем применяет фильтрацию."""
    return published_posts(Post.objects.all())


def get_category_posts(category):
    """Фильтрует публикации выбранной категории."""
    return published_posts(category.posts.all())
