from django.shortcuts import render, get_object_or_404
from django.http import Http404
from django.utils import timezone
from blog.models import Post, Category

POSTS_PER_PAGE = 5


def get_published_posts():
    return Post.objects.filter(
        pub_date__lte=timezone.now(),
        is_published=True,
        category__is_published=True
    )


def index(request):
    template_name = 'blog/index.html'
    post = get_published_posts()
    context = {
        'post': post[:POSTS_PER_PAGE],
    }
    return render(request, template_name, context)


def post_detail(request, id):
    template_name = 'blog/detail.html'
    post = get_object_or_404(
        get_published_posts(),
        pk=id
    )

    context = {
        'post': post,
    }

    return render(request, template_name, context)


def category_posts(request, category_slug):
    template_name = 'blog/category.html'
    try:
        category = Category.objects.get(slug=category_slug)
    except Category.DoesNotExist:
        raise Http404('Категория не найдена')

    if not category.is_published:
        raise Http404('Категория не опубликована')

    post = Post.objects.filter(
        category=category,
        is_published=True,
        pub_date__lte=timezone.now()
    )

    context = {
        'category': category,
        'post': post
    }
    return render(request, template_name, context)
