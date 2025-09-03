# from django.db import models



# class Blog(models.Model):
#     title = models.CharField(max_length=200)
#     content = models.TextField()
#     created_at = models.DateTimeField(auto_now_add=True)   

#     def __str__(self):
#         return self.title


# class Student(models.Model):
#     name = models.CharField(max_length=100)
#     country = models.CharField(max_length=50)
#     contact_number = models.CharField(max_length=20)       

#     def __str__(self):
#         return self.name


from django.db import models


class Blog(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    image = models.ImageField(upload_to="blog_images/", blank=True, null=True)  # new field added

    def __str__(self):
        return self.title


class Student(models.Model):
    name = models.CharField(max_length=100)
    country = models.CharField(max_length=50)
    contact_number = models.CharField(max_length=20)

    def __str__(self):
        return self.name

