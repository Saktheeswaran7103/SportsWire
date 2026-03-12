from .models import Category, Post


def global_context(request):
    """Makes categories and breaking_news available on every template."""
    return {
        'categories':    Category.objects.all(),
        'breaking_news': Post.objects.filter(published=True, is_breaking=True)[:5],
    }
