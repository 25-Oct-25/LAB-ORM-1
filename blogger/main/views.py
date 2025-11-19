from django.shortcuts import render, redirect
from django.http import HttpRequest, HttpResponse
from .models import Post

# Create your views here.

def home_view(request:HttpRequest):
    posts = Post.objects.filter(is_published=True).order_by('-published')
    return render(request, 'main/home.html', {"posts":posts})

def add_post_view(request:HttpRequest):
    if request.method == "POST":
        title = request.POST.get("title")
        content = request.POST.get("content")
        is_published = request.POST.get("is_published") == "on"
        img=request.FILES.get("img")

        new_post = Post(
            title=title,
            content=content,
            is_published=is_published,
            img=img
        )
        new_post.save() 
        return redirect("main:home")
    return render(request,'main/add_post.html')

def post_detail_view(request:HttpRequest,post_id:int):

    post=Post.objects.get(pk=post_id)

    return render(request,'main/post_detail.html', {"posts":post})

def update_post_view(request:HttpRequest,post_id=int ):

    post=Post.objects.get(pk=post_id)

    if request.method == "POST":
        post.title = request.POST.get("title")
        post.content = request.POST.get("content")
        post.is_published = request.POST.get("is_published") == "on"
        img = request.FILES.get("img")
        if img:
            post.img = img
        post.save()
        return redirect("main:post_detail", post_id=post.id)

    return render(request, "main/update_post.html", {"posts": post})

def delete_post_view(request:HttpRequest, post_id:int):
    post = Post.objects.get(pk=post_id)

    if request.method == "POST":
        post.delete()
        return redirect("main:home")

    return render(request, "main/delete_post.html", {"posts": post})
