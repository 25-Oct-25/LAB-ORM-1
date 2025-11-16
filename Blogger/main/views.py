from django.shortcuts import render, redirect
from .models import Post
from django.utils import timezone
from django.shortcuts import render, redirect, get_object_or_404

def home_view(request):
    posts=Post.objects.all()
    return render(request, "main/home.html", {'posts': posts})


def add_post(request):
    if request.method == "POST": 
        
        title = request.POST.get('title')
        content = request.POST.get('content')
        is_published = request.POST.get(' is_published ') == 'on'
        published_at = request.POST.get(' published_at')
        if not published_at :
            published_at = timezone.now()
            
        image = request.FILES.get('image') 
        
        Post.objects.create(
            title=title,
            content=content,
            is_published=is_published,
            published_at=published_at,
            image=image  
        )
            
        Post.objects.create(title=title, content=content, is_published=is_published, published_at=published_at)   
        return redirect('main:home_view')

    return render(request, "main/add_post.html")  

def post_detail(request, post_id):
    post = Post.objects.get(id=post_id)
    return render(request, 'main/post_detail.html', {'post': post})


def update_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    post.save()  
    return redirect('main:home_view')
    
    
def delete_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    post.delete()  
    return redirect('main:home_view') 
    

  
