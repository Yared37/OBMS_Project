from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.contrib.auth.forms import AuthenticationForm

class UserSignupform(UserCreationForm):
    email = forms.EmailField()
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

class UserUpdateForm(forms.ModelForm):
    email = forms.EmailField()    
    profession = forms.CharField(
        max_length=100,  # adjust max length as you want
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'input-field w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-200',
            'placeholder': 'Your profession',
        })
    )
    
    class Meta:
        model = User  # or your custom user/profile model
        fields = ['username', 'email', 'profession'] 