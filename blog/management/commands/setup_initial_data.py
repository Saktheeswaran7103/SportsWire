from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from blog.models import Category
import os


class Command(BaseCommand):
    help = 'Creates default superuser and categories (safe to re-run)'

    def handle(self, *args, **options):
        self._create_superuser()
        self._create_categories()

    def _create_superuser(self):
        username = os.environ.get('DJANGO_SUPERUSER_USERNAME', 'admin')
        email    = os.environ.get('DJANGO_SUPERUSER_EMAIL',    'admin@sportsblog.com')
        password = os.environ.get('DJANGO_SUPERUSER_PASSWORD', 'Admin@1234')

        if User.objects.filter(username=username).exists():
            self.stdout.write(f'  Superuser "{username}" already exists — skipping.')
        else:
            User.objects.create_superuser(username=username, email=email, password=password)
            self.stdout.write(self.style.SUCCESS(f'  Superuser "{username}" created.'))

    def _create_categories(self):
        defaults = [
            ('Football',   '⚽'),
            ('Cricket',    '🏏'),
            ('Basketball', '🏀'),
            ('Tennis',     '🎾'),
            ('VolleyBall', '🏐'),
            ('Hockey',     '🏑'),
            ('Boxing',     '🥊'),
            ('Athletics',  '🏃'),
        ]
        for name, icon in defaults:
            obj, created = Category.objects.get_or_create(
                name=name,
                defaults={'icon': icon}
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'  Category "{name}" created.'))
            else:
                self.stdout.write(f'  Category "{name}" already exists — skipping.')
