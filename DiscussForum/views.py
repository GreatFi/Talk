from django.shortcuts import render, redirect
from .forms import *
from django.contrib.auth import login, logout
from .models import *
# Create your views here.

def home(request):

    posts = Post.objects.all().order_by('-date')
    # comments = Comments.objects.all().count()

    context = {
        "posts" : posts,
        # "comments" : comments,
    }
    context["all_categories"] = Category.objects.all()
    return render(request, 'home.html', context)

def signup(request):

    if request.method == "POST":
        form = SignupForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = SignupForm()
    return render(request, 'signup.html', {'form': form})


def login_page(request):

    if request.method == "POST":
        form = LoginForm(request, data=request.POST)

        if form.is_valid():
            
            user = form.get_user()
            login(request, user)
            return redirect("home")
    else:
        form = LoginForm()        
    return render(request, 'login.html', {"form" : form})

def create(request):

    if request.method == "POST":
        
        title = request.POST.get('title')
        body = request.POST.get("content")
        selected_category = request.POST.get("cate")
        category_obj = Category.objects.get(category_name = selected_category)
        
        Post.objects.create(
            title = title,
            body = body,
            category = category_obj,
            author = request.user
        )
        return redirect("home")
    else:
        categories = Category.objects.all()
        context = {
            "categories" : categories
        }

    return render(request, 'create.html', context)


def profile(request):
    post_profile = Post.objects.filter(author=request.user)
    replies = Comments.objects.filter(author = request.user)
    active_tab = request.GET.get('tab', 'posts')

    if active_tab == "posts":
        profiles = post_profile
    else:
        profiles = replies

    context = {
        "profiles" : profiles,
        "active_tab" : active_tab
    }
    return render(request, 'profile.html', context)


def tech(request, id):
    category = Category.objects.get(id=id)
    tech = Post.objects.filter(category_id=id).order_by('-date')

    context = {
        "techs": tech,
        "category": category
    }
    return render(request, 'tech.html', context)


def Logout_view (request):
    logout(request)
    return redirect('login')
    
    
def full_post(request, id=id):
    posts = Post.objects.get(id=id)

    if request.method == "POST":
        comment_text = request.POST.get("comment")
        parent_id = request.POST.get("parent_id")  # Get the parent ID
        
        # If parent_id exists, this na reply

        if parent_id:
            parent_comment = Comments.objects.get(id=parent_id) 
        else:
            parent_comment = None
        
        Comments.objects.create(
            post = posts,
            comment = comment_text,
            parent = parent_comment,
            author = request.user
        )
        return redirect('postdet', id=posts.id)
    comment = Comments.objects.filter(post=posts, parent =None).order_by('-date')

    context ={
        "posts": posts,
        "comments": comment
    }
    posts.views_count += 1
    posts.save()
    return render(request, 'post.html', context)


def edit_post(request, id):
    edits = Post.objects.get(id=id)

    if request.method == "POST":
        edits.title = request.POST.get('title', edits.title)
        edits.body = request.POST.get("content", edits.body)

        selected_category = request.POST.get("cate")
        if selected_category:
            edits.category = Category.objects.get(category_name=selected_category)

        edits.save()
        return redirect("profile")
    
    categories = Category.objects.all()
    return render(request, "edit.html", {
        "edits": edits,
        "categories": categories
    })


def delete_post(request, id):

    dele = Post.objects.get(id=id)
    dele.delete()
    return redirect("profile") 
    
def edit_comment(request, id):
    comment = Comments.objects.get(id=id)

    if request.method == "POST":
        comment.comment = request.POST.get("comment", comment.comment)
        comment.save()
        return redirect('postdet', id=comment.post.id)
    
    return render(request, "edit_comment.html", {
        "comment": comment
    })

def delete_comment(request, id):
    comment = Comments.objects.get(id=id)
    comment.delete()
    return redirect('postdet')
