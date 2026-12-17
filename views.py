from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .models import Post, Comment, Like, Follow

def home(request):
    posts = Post.objects.select_related("author").prefetch_related("likes", "comments__author")
    return render(request, "network/home.html", {"posts": posts})

def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Your account is ready. Welcome!")
            return redirect("home")
    else:
        form = UserCreationForm()
    return render(request, "network/signup.html", {"form": form})

@login_required
@require_POST
def create_post(request):
    content = request.POST.get("content", "").strip()
    if content:
        Post.objects.create(author=request.user, content=content[:1000])
        messages.success(request, "Post published.")
    else:
        messages.error(request, "Write something before publishing.")
    return redirect("home")

@login_required
@require_POST
def delete_post(request, post_id):
    post = get_object_or_404(Post, id=post_id, author=request.user)
    post.delete()
    messages.success(request, "Post deleted.")
    return redirect("home")

@login_required
@require_POST
def toggle_like(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    like, created = Like.objects.get_or_create(post=post, user=request.user)
    if not created:
        like.delete()
    return redirect(request.META.get("HTTP_REFERER", "home"))

@login_required
@require_POST
def add_comment(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    content = request.POST.get("content", "").strip()
    if content:
        Comment.objects.create(post=post, author=request.user, content=content[:400])
    return redirect(request.META.get("HTTP_REFERER", "home"))

def profile(request, username):
    profile_user = get_object_or_404(User, username=username)
    posts = profile_user.posts.select_related("author").prefetch_related("likes", "comments__author")
    is_following = request.user.is_authenticated and Follow.objects.filter(follower=request.user, followed=profile_user).exists()
    return render(request, "network/profile.html", {
        "profile_user": profile_user, "posts": posts, "is_following": is_following,
        "followers_count": profile_user.followers.count(),
        "following_count": profile_user.following.count(),
    })

@login_required
@require_POST
def toggle_follow(request, username):
    target = get_object_or_404(User, username=username)
    if target == request.user:
        messages.error(request, "You cannot follow your own account.")
        return redirect("profile", username=username)
    relation, created = Follow.objects.get_or_create(follower=request.user, followed=target)
    if not created:
        relation.delete()
    return redirect("profile", username=username)
