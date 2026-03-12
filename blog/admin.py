from django.contrib import admin
from .models import Post, Category, Comment, Like, Bookmark, Newsletter


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display  = ['title', 'author', 'category', 'is_breaking', 'published', 'views_count', 'created_at']
    list_filter   = ['published', 'is_breaking', 'category']
    search_fields = ['title', 'content']
    list_editable = ['is_breaking', 'published']
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields = ['views_count', 'created_at', 'updated_at']


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'icon']


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['user', 'post', 'created_at']


admin.site.register(Like)
admin.site.register(Bookmark)
admin.site.register(Newsletter)
