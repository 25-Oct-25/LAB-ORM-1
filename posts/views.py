from django.shortcuts import render, redirect
from .models import Post
from .forms import PostForm

def home(request):
    posts = Post.objects.filter(is_published=True).order_by("-published_at")
    return render(request, "posts/home.html", {"posts": posts})

def add_post(request):
    if request.method == "POST":
        title = request.POST.get("title")
        content = request.POST.get("content")
        image = request.FILES.get("image")
        is_published = request.POST.get("is_published") == "on"

        Post.objects.create(
            title=title,
            content=content,
            image=image,
            is_published=is_published
        )

        return redirect("home")

    return render(request, "posts/add_post.html")

def post_detail(request, pk):
    post = Post.objects.get(id=pk)
    return render(request, "posts/post_detail.html", {"post": post})

def edit_post(request, pk):
    post = Post.objects.get(id=pk)

    if request.method == "POST":
        post.title = request.POST.get("title")
        post.content = request.POST.get("content")
        post.is_published = request.POST.get("is_published") == "on"

        if "image" in request.FILES:
            post.image = request.FILES["image"]

        post.save()
        return redirect("post_detail", pk=post.id)

    return render(request, "posts/edit_post.html", {"post": post})

def delete_post(request, pk):
    post = Post.objects.get(id=pk)
    if request.method == "POST":
        post.delete()
        return redirect("home")
    return render(request, "posts/delete_post.html", {"post": post})
