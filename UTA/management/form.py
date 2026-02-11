from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import energetic_system_L1


class CustomUserCreationForm(UserCreationForm):
    password1 = forms.CharField(
        label= "Password",
        strip= False,
        widget=forms.PasswordInput(attrs={'autocomplete':'new-password'}),
    )
    password2 = forms.CharField(
        label="Password confirmation",
        widget=forms.PasswordInput(attrs={'autocomplete':'new-password'}),
        strip=False
    )
    
    class Meta(UserCreationForm.Meta):
        fields = UserCreationForm.Meta.fields + ("password1", "password2")

class energetic_systemForm(forms.ModelForm):
    class Meta:
        model =  energetic_system_L1
        fields = '__all__'