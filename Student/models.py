from django.db import models

# Create your models here.


class Person(models.Model):
    name = models.CharField(max_length=255)
    age = models.IntegerField()




# class Registration(models.Model):
#     username = models.CharField(max_length=255)
#     first_name = models.CharField(max_length=255)
#     last_name = models.CharField(max_length=255)
#     email = models.EmailField()
#     password = models.PASSOWORD()
#     password2 = models.Password()

# class Student(models.Model):
#     name = models.CharField(max_length=255)
#     age = models.IntegerField(null=True)

#     class Meta:
#         db_table= 'Student'
    
#     def __str__(self):
#         return self.name


# # class Registration(models.Model):
# #     name:


# class Student(models.Model):
#     name = models.CharField(max_length=255)
#     email = models.EmailField(null=True, blank=True)
#     username = models.CharField(max_length=255)
#     # profile_pic = models.

# class Product(models.Model):
#     name = models.CharField(max_length=255)
#     age = models.IntegerField(null=True)

#     def __str__(self):
#         return self.name

# class Sub_product(modls.Model):
#     name = models.CharField(max_length=255)
#     Product = models.ForeignKey(Product, on_delete=models.CASCADE)
#     date = models.DateTimeField(aut)
    
#     def __str__(self):
#         return self.name




# author = Author.objects.get(name='Alice')
# post = Post.objects.filter(author = author)

# post = Post.objects.get(title='My first post')
# comment = Comment.objects.filter(post=post)

# post = Post.objects.get(id =1)
# Comment.objects.create(
#     post=post,
#     name = 'John',
#     body = 'Great one'

# )