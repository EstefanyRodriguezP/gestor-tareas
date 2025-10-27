from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class TaskForm(forms.Form):
    title = forms.CharField(max_length=120, label='Título', widget=forms.TextInput(attrs={'class':'form-control'}))
    description = forms.CharField(label='Descripción', widget=forms.Textarea(attrs={'class':'form-control', 'rows':3}), required=False)

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=False, widget=forms.EmailInput(attrs={'class':'form-control'}))

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")
        widgets = {
            'username': forms.TextInput(attrs={'class':'form-control'}),
        }