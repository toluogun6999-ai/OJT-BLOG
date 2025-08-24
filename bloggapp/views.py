
# from .models import Blogpost
# Create your views here.
# blog/views.py
# Replace the entire content of blog/views.py with this:

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from .models import Blog, Category
from .forms import BlogForm

def home(request):
    """Display home page with 3 most recent blogs"""
    recent_blogs = Blog.objects.filter(is_published=True)[:3]
    return render(request, 'blog/home.html', {'recent_blogs': recent_blogs})

def all_blogs(request):
    """Display all blogs with pagination"""
    blogs = Blog.objects.filter(is_published=True)
    paginator = Paginator(blogs, 6)  # Show 6 blogs per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'blog/all_blogs.html', {'page_obj': page_obj})

def blog_detail(request, pk):
    """Display individual blog post"""
    blog = get_object_or_404(Blog, pk=pk, is_published=True)
    return render(request, 'blog/blog_detail.html', {'blog': blog})

@login_required
def create_blog(request):
    """Create a new blog post"""
    if request.method == 'POST':
        form = BlogForm(request.POST)
        if form.is_valid():
            blog = form.save(commit=False)
            blog.writer = request.user
            blog.save()
            messages.success(request, 'Blog post created successfully!')
            return redirect('blog:blog_detail', pk=blog.pk)
    else:
        form = BlogForm()
    
    return render(request, 'blog/create_blog.html', {'form': form})

@login_required
def edit_blog(request, pk):
    """Edit existing blog post"""
    blog = get_object_or_404(Blog, pk=pk, writer=request.user)
    
    if request.method == 'POST':
        form = BlogForm(request.POST, instance=blog)
        if form.is_valid():
            form.save()
            messages.success(request, 'Blog post updated successfully!')
            return redirect('blog:blog_detail', pk=blog.pk)
    else:
        form = BlogForm(instance=blog)
    
    return render(request, 'blog/edit_blog.html', {'form': form, 'blog': blog})