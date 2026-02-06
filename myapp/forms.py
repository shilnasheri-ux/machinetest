from django import forms
from.models import *
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User




class userform(forms.ModelForm):
    class Meta:
        model=employee
        fields="__all__"
