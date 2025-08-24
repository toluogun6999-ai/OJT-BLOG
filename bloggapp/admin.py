from django.contrib import admin
# from.models import Blogpost
# Register your models here.
# admin.site.register(Blogpost)
from .models import Blog, Category



@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_at']
    search_fields = ['name']

@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = ['title', 'writer', 'category', 'is_published', 'created_at']
    list_filter = ['category', 'is_published', 'created_at']
    search_fields = ['title', 'body']
    list_editable = ['is_published']
    raw_id_fields = ['writer']