from django.shortcuts import render, redirect
from .forms import PostForm
from .models import *
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.shortcuts import get_object_or_404


# Create your views here.
def post_show(request):
    posts = PostBlog.objects.filter(status='published')
    return render(request, 'blog_app/show.html', {'posts': posts})


def post_details(request, id):
    post = get_object_or_404(PostBlog, id=id)
    return render(request, 'blog_app/detail.html', {'post': post})


@login_required
def post_create(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
        return redirect('blog:post_show')
    else:
        form = PostForm()
    return render(request, 'blog_app/create.html', {'form': form})


@login_required
def post_update(request, id):
    post = get_object_or_404(PostBlog, id=id)
    if post.author != request.user:
        return HttpResponseForbidden("You are not allowed to edit this post")
    if request.method == "POST":
        form = PostForm(request.POST or None, instance=post)
        if form.is_valid():
            form.save()
            return redirect('blog:post_show')
    else:
        form = PostForm(instance=post)

    return render(request, 'blog_app/create.html', {'form': form})


@login_required
def post_delete(request, id):
    post = get_object_or_404(PostBlog, id=id)
    if post.author != request.user:
        return HttpResponseForbidden("You are not allowed to delete this post")
    if request.method == 'POST':
        post.delete()
        return redirect('blog:post_show')
    return render(request, 'blog_app/delete.html', {'post': post})
