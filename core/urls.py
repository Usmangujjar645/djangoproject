from django.urls import path
from django.contrib.auth import views as auth_views
from .views import home, SignupView, user_page, BlogDetailView 
from . import views
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from .views import CreateBlogView

urlpatterns = [
    path('', home, name='index.html'),
    path('signup/', SignupView.as_view(), name='signup'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('user/', user_page, name='user'),
    # blog detail expects pk: /blog/5/
    path('blog/<int:pk>/', BlogDetailView.as_view(), name='blog-detail'),
    path('blog/detail/<int:pk>/', views.blog_detail, name="blog-detail"), 
    path("create-blog/", views.create_blog, name="create-blog"),
     path("create-blog/", CreateBlogView.as_view(), name="create_blog"), 
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)