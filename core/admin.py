# from django.contrib import admin
# from .models import Student, Blog

# @admin.register(Student)
# class StudentAdmin(admin.ModelAdmin):
#     list_display = ("id", "name", "country", "contact_number")
#     search_fields = ("name", "country")

# @admin.register(Blog)
# class BlogAdmin(admin.ModelAdmin):
#     list_display = ("id", "title", "created_at")
#     search_fields = ("title",)


from django.contrib import admin
from .models import Blog, Student

@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "created_at")   

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "country", "contact_number")  # 