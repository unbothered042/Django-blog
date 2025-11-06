from django.shortcuts import render, redirect,get_object_or_404
from .models import Blog, Reaction, Comment
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .models import Blog, Reaction, Comment
from django.contrib import messages
from .forms import PostForm
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required

# Create your views here.


def blogview(request):
    # blogs = Blog.objects.all()
    blogs = Blog.objects.filter(approved=True).order_by('-created_at')
    # blogs = Blog.objects.filter(id=1)
    # blogs = Blog.objects.filter(author=1)
    # blogs = Blog.objects.get(id=1)
    # print(blogs)

    return render(request, "blog/blog.html", context={'blogs': blogs})

@login_required
def singleBlog(request,blog_id):
    blog = Blog.objects.get(id=blog_id)
    video_id = None
    if "youtube.com/watch?v=" in blog.content:
        video_id = blog.content.split("youtube.com/watch?v=")[-1].split()[0]
        embed_link = f"https://www.youtube.com/embed/{video_id}" if video_id else None
    return render(request, "blog/single.html", context={'blog': blog, "embed_link": embed_link})

def addPost(request):
    if request.method =="POST":
        try:
            title = request.POST.get('title')
            image = request.FILES.get('image') 
            content = request.POST.get('content')
            author = request.user
            Blog.objects.create(
            title=title,
            content=content,
            image=image,
            author=author
        )
            
        except Exception as e:
            messages.success(request, f"An error occurred: {e}")
        return redirect('blog')
    else:
        return render(request, 'blog/postForm.html')
    

@login_required
def addPost2(request):
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            messages.success(request, "Blog post added successfully.")
            return redirect('blog')
        else:
            messages.success(request, "Error occured while adding blog. Please check form")
            return render(request, 'blog/postFrom2.html', context={'from': form})

    else:
        form = PostForm()
        return render(request, 'blog/postForm2.html', context={'form': form})
    

@login_required
def editPost(request, pk):
    blog = get_object_or_404(Blog, pk=pk)
    if request.method == "POST":
        try:
            title = request.POST.get('title')
            content = request.POST.get('content')
            image = request.FILES.get('image')
            
            blog.title = title
            blog.content = content
            if image:
                blog.image = image
            blog.save()

            messages.success(request, "Blog post updated successfully.")
            return redirect('blog')
        except Exception as e:
            messages.error(request, f"An error occurred: {e}")

    return render(request, 'blog/editpost.html', {'blog': blog})

@login_required
def editPost2(request, blog_id):
    post = get_object_or_404(Blog, id=blog_id)
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES, instance = post)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            messages.success(request, "Blog post Edited successfully.")
            return redirect('single-blog', blog_id)
        else:
            messages.error(request, "Error occured while Editing blog. Please check form")
            return render(request, 'blog/postForm2.html', context={'form': form})

    else:
        form = PostForm(instance=post)
        return render(request, 'blog/postForm2.html', context={'form': form})
    

@login_required
def deletePost(request, pk):
    blog = get_object_or_404(Blog, pk=pk)
    if request.method == "POST":
        blog.delete()
        messages.success(request, "Blog deleted successfully.")
        return redirect("blog")   
    return render(request, "blog/deletepost.html", {"blog": blog})


@login_required
def manage_blogs(request):
    blogs = Blog.objects.all().order_by('-created_at')
    return render(request, 'blog/manage_blogs.html', {'blogs': blogs})

@login_required
def approve_blog(request, blog_id):
    blog = get_object_or_404(Blog, id=blog_id)
    blog.approved = True
    blog.save()
    messages.success(request, f'Blog "{blog.title}" approved.')
    return redirect('manage-blogs')

@login_required
def delete_blog(request, blog_id):
    blog = get_object_or_404(Blog, id=blog_id)
    if request.method == 'POST':
        blog.delete()
        messages.success(request, 'Blog deleted successfully.')
        return redirect('manage-blogs')
    return render(request, 'blog/deletepost.html', {'blog': blog})

@require_POST
@login_required
def add_reaction(request, blog_id):
    emoji = request.POST.get('emoji')
    blog = get_object_or_404(Blog, id=blog_id)
    Reaction.objects.update_or_create(blog=blog, user=request.user, defaults={'emoji': emoji})
    return JsonResponse({'success': True})

@require_POST
@login_required
def add_comment(request, blog_id):
    text = request.POST.get('text')
    blog = get_object_or_404(Blog, id=blog_id)
    Comment.objects.create(blog=blog, user=request.user, text=text)
    return JsonResponse({'success': True})