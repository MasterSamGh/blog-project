from django import forms
from django.contrib.auth.models import User


class UserRegisterForm(forms.Form):
    user_name = forms.CharField(max_length=100,
                                widget=forms.TextInput(attrs={'placeholder': 'نام کاربری را وارد نمخایید'}))
    email = forms.EmailField()
    fname = forms.CharField(max_length=50)
    lname = forms.CharField(max_length=50)
    password_1 = forms.CharField(max_length=20,
                                 widget=forms.PasswordInput(attrs={'placeholder': 'پسورد خود را وارد نمایید'}))
    password_2 = forms.CharField(max_length=20,
                                 widget=forms.PasswordInput(attrs={'placeholder': 'پسورد خود را دوباره وارد نمایید'}))

    def clean_username(self):
        user = self.cleaned_data['user_name']
        if User.objects.filter(username=user).exists():
            raise forms.ValidationError('نام کاربری تکراری است')
        return user

    def clean_email(self):
        email = self.cleaned_data['email']
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError('پست الکترونیکی تکراری است')
        return email

    def clean_password_2(self):
        pass1 = self.cleaned_data['password_1']
        pass2 = self.cleaned_data['password_2']
        if pass1 != pass2:
            raise forms.ValidationError('password not match')
        elif len(pass2) < 8:
            raise forms.ValidationError('پسورد می بایست بیشتر از 8 کاراکتر باشد')
        elif not any(x.isupper() for x in pass2):
            raise forms.ValidationError('پسورد می بایست شامل حداقل یک کاراکتر بزرگ باشد')
        return pass2


class UserLoginForm(forms.Form):
    user = forms.CharField()
    password = forms.CharField()
