

from django.urls import path
from . import views

app_name = 'blog'

urlpatterns = [
    path('', views.home, name='home'),
    path('blogs/', views.all_blogs, name='all_blogs'),
    path('blog/<int:pk>/', views.blog_detail, name='blog_detail'),
    path('create/', views.create_blog, name='create_blog'),
    path('blog/<int:pk>/edit/', views.edit_blog, name='edit_blog'),
]