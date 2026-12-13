from django import forms


class UserRegisterForm(forms.Form):
    first_name = forms.CharField()
    last_name = forms.CharField()
    username = forms.CharField(max_length=150)
    email = forms.EmailField()
    password = forms.CharField(max_length=128)
    
class UserLoginForm(forms.Form):
    username = forms.CharField()
    password = forms.CharField()
    