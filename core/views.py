


from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.generic import DetailView
from .models import Blog, Student   #  tumhare models honay chahiye
from django.urls import reverse_lazy
from django.views import View
from .models import Blog
from .forms import BlogForm




class BlogDetailView(View):
    def get(self, request):
        return render(request, "blog_detail.html")



# Home Page
def home(request):
    return render(request, "index.html")


# Signup View
class SignupView(View):
    def get(self, request):
        form = UserCreationForm()
        return render(request, "signup.html", {"form": form})

    def post(self, request):
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Account created successfully! Please login.")
            return redirect("login")
        else:
            messages.error(request, "Error creating account. Please try again.")
        return render(request, "signup.html", {"form": form})


# User Page (after login)
@login_required
def user_page(request):
    students = Student.objects.all()  # 👈 tumhara student model
    blogs = Blog.objects.all()
    return render(request, "user.html", {"students": students, "blogs": blogs})


# Blog Detail (Class-based View)
class BlogDetailView(DetailView):
    model = Blog
    template_name = "blog-detail.html"
    context_object_name = "blog"


# Blog Detail (Function-based View - optional)
def blog_detail(request, pk):
    blog = get_object_or_404(Blog, pk=pk)
    return render(request, "blog-detail.html", {"blog": blog})


# Create Blog Page
@login_required
def create_blog(request):
    if request.method == "POST":
        tital = request.POST.get("tital")
        desc = request.POST.get("desc")
        img = request.FILES.get("blog_image")  # agar image hai

        blog = Blog.objects.create(
            tittel=tital,
            description=desc,
            blog_image=img
        )
        messages.success(request, "Blog created successfully!")
        return redirect("user")

    return render(request, "create-blog.html")




def create_blog(request):
    if request.method == 'POST':
        form = BlogForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('user')  # redirect to user page ya blog list
    else:
        form = BlogForm()
    return render(request, 'create-blog.html', {'form': form})

def user_page(request):
    blogs = Blog.objects.all()
    return render(request, 'user.html', {'blogs': blogs})