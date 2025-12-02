from django.shortcuts import render, redirect
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import authenticate, login, logout
from .forms import RegisterForm, AddPostForm
from .models import CustomUser, Post, Comment
from django.contrib.auth.decorators import login_required
# Create your views here.
def home_page(request):
    posts = Post.objects.all().order_by('-created_at')
    context = {
        'posts': posts
    }
    return render(request, 'home.html', context)

def login_page(request):
    if request.method=='POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(username=username, password=password)
            print(username, password)
            if user is not None:
                login(request, user)
                return redirect('home')
    else:
        form = AuthenticationForm()
    context = {
        'form': form
    }
    return render(request, 'login.html', context)


def register_page(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST, request.FILES)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            first_name = form.cleaned_data['first_name']
            last_name = form.cleaned_data['last_name']
            phone_number = form.cleaned_data['phone_number']
            avatar = form.cleaned_data['avatar']
            user = CustomUser.objects.create_user(
                username=username,
                password=password,
                first_name=first_name,
                last_name=last_name,
                phone_number=phone_number,
                avatar=avatar
            )
            user.set_password(password)
            user.save()
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})

@login_required(login_url='login')
def add_post_view(request):
    if request.method=='POST':
        form = AddPostForm(request.POST, request.FILES)
        if form.is_valid():
            image = form.cleaned_data['image']
            title = form.cleaned_data['title']
            author = request.user
            Post.objects.create(title=title, image=image, author=author)
            return redirect('home')
    else:
        form = AddPostForm()
    return render(request, 'add_post.html', {'form': form})


def profile_page(request):
    posts = Post.objects.filter(author=request.user)
    user_data = CustomUser.objects.get(id=request.user.id)
    context = {
        'user_data': user_data,
        'posts': posts
    }
    return render(request, 'profile.html', context)


def logout_view(request):
    logout(request)
    return redirect('home')

def add_comment(request, id):
    post = Post.objects.get(id=id)
    comments = Comment.objects.filter(post=post)
    if request.method == 'POST':
        comment = request.POST['comment']
        author = request.user
        Comment.objects.create(author=author, text=comment, post=post)
        return redirect('add_comment', post.id)
    context = {
        'comments': comments,
        'post': post
    }
    return render(request, 'add_comment.html', context)