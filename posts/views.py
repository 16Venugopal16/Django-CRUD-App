from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Post

@login_required
def post_list(request):
    posts = Post.objects.filter(user=request.user)
    return render(request, 'posts/post_list.html', {'posts': posts})

@login_required
def post_create(request):
    if request.method == "POST":
        title = request.POST['title']
        content = request.POST['content']
        Post.objects.create(title=title, content=content, user=request.user)
        return redirect('post_list')

    return render(request, 'posts/post_form.html')

@login_required
def post_edit(request, id):
    post = get_object_or_404(Post, id=id, user=request.user)

    if request.method == "POST":
        post.title = request.POST['title']
        post.content = request.POST['content']
        post.save()
        return redirect('post_list')

    return render(request, 'posts/post_form.html', {'post': post})

@login_required
def post_delete(request, id):
    post = get_object_or_404(Post, id=id, user=request.user)
    post.delete()
    return redirect('post_list')
