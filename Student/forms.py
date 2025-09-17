from django import forms
# from .models import Student
# from django.forms import ModelForm
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2']



class UserUpdateForm(forms.ModelForm):

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'is_staff', 'is_active']

        # widgets = {
        #     "username": forms.TextInput(
        #         attrs={
        #             "class": "form-control form-control-lg",
        #             "placeholder": "Username",
        #             "id": "form3Example1cg",
        #             "data-mdb-input-init": "",
        #         }
        #     ),
        #     "first_name": forms.TextInput(
        #         attrs={
        #             "class": "form-control form-control-lg",
        #             "placeholder": "First name",
        #             "id": "form3Example2cg",
        #             "data-mdb-input-init": "",
        #         }
        #     ),
        #     "last_name": forms.TextInput(
        #         attrs={
        #             "class": "form-control form-control-lg",
        #             "placeholder": "Last name",
        #             "id": "form3Example2dg",
        #             "data-mdb-input-init": "",
        #         }
        #     ),
        # }




# class StudentForm(forms.ModelForm):
#     class Meta:
#         model = Student
        # fields = ['name', 'age']