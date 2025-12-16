from django.contrib.auth.forms import  UserCreationForm, AuthenticationForm
from django.core.exceptions import ValidationError
from django import forms
from django.contrib.auth.models import User
# Create your forms here.

class SignupForm(UserCreationForm):
    
    username = forms.CharField(
        max_length = 50,
        required = True,

        widget = forms.TextInput(attrs={
            "class" : "username",
            "placeholder" : "enter your username",
        })
    )
    first_name = forms.CharField(
        max_length = 50,
        required = True,

        widget = forms.TextInput(attrs={
            "class" : "firstname",
            "placeholder" : "enter your firstname",
        })
    )
    last_name = forms.CharField(
        max_length = 50,
        required = True,

        widget = forms.TextInput(attrs={
            "class" : "lastname",
            "placeholder" : "enter your lastname",
        })
    )
    email = forms.EmailField(
        max_length = 50,
        required = True,

        widget = forms.EmailInput(attrs={
            "class" : "email",
            "placeholder" : "enter your email",
        })
    )
    password1 = forms.CharField(
        max_length = 50,
        required = True,

        widget = forms.PasswordInput(attrs={
            "class" : "password",
            "placeholder" : "enter your password",
        })
    )

    password2 = forms.CharField(
        max_length = 50,
        required = True,

        widget = forms.PasswordInput(attrs={
            "class" : "password",
            "placeholder" : "confirm your password",
        })
    )

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email']

    def clean_email(self):
        email = self.cleaned_data.get("email")

        if User.objects.filter(email=email).exists():
            raise ValidationError("this email is already in use")
        return email
    def clean_username(self):
        username = self.cleaned_data.get("username")

        if User.objects.filter(username=username).exists():
            raise ValidationError("Username is already taken")    
        return username

class LoginForm(AuthenticationForm):
    username = forms.CharField(
        max_length = 50,
        required = True,

        widget = forms.TextInput(attrs={
            "class" : "username",
            "placeholder" : "enter your username",
        })
    )

    password = forms.CharField(
        max_length = 50,
        required = True,

        widget = forms.PasswordInput(attrs={
            "class" : "password",
            "placeholder" : "enter your password",
        })
    )

    