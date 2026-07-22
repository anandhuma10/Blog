
from tokenize import Comment

from django.shortcuts import redirect, render
from . models import Blog
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login ,logout


# Create your views here.

def home(request):
    blogs = Blog.objects.all()
    context={
        'blogs': blogs
        }
    return render(request, 'home.html', context)

def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')

def content(request, id):
    blog = Blog.objects.get(id=id)
    context = {
        'blog': blog
    }
    return render(request, 'blogcontent.html', context)


def signup(request):
    if request.method == "POST":
        full_name = request.POST.get("full_name")
        email = request.POST.get("email")
        password = request.POST.get("password")

        # Check if email already exists
        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists!")
            return redirect("signup")

        # Check if username already exists
        if User.objects.filter(username=full_name).exists():
            messages.error(request, "Username already exists!")
            return redirect("signup")

        User.objects.create_user(
            username=full_name,
            email=email,
            password=password
        )

        messages.success(request, "Account created successfully. Please log in.")
        return redirect("Login")   # Use your URL name here

    return render(request, "signup.html")

def Login(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        print("Email:", email)
        print("Password:", password)

        try:
            user_obj = User.objects.get(email=email)
            print("Found user:", user_obj.username)

            user = authenticate(
                request,
                username=user_obj.username,
                password=password
            )

            print("Authenticated:", user)

        except User.DoesNotExist:
            print("No user found with this email")
            user = None

        if user is not None:
            auth_login(request, user)
            return redirect('home')

        return render(request, 'login.html', {
            'error': 'Invalid email or password.'
        })

    return render(request, 'login.html')

def Logout(request):
    logout(request)
    return redirect('home')  # Redirect to the login page after logout 

def comment(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        blog_id = request.POST.get('blog_id')
        comment_text = request.POST.get('comment')

        # Get the blog instance
        try:
            blog_instance = Blog.objects.get(id=blog_id)
        except Blog.DoesNotExist:
            messages.error(request, "Blog not found.")
            return redirect('home')

        # Create a new comment
        Comment.objects.create(
            name=name,
            blogparent=blog_instance,
            comment=comment_text
        )

        messages.success(request, "Comment added successfully.")
        return redirect('content', id=blog_id)

    return redirect('home')  # Redirect to home if not a POST request
