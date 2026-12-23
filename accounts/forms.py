from django import forms
from .models import User

class UserForm(forms.ModelForm):
    password=forms.CharField(widget=forms.PasswordInput())
    confirmed_password=forms.CharField(widget=forms.PasswordInput)
    class Meta:
        model=User
        fields=['first_name','last_name','username','email','password','confirmed_password']

    def clean(self):
        Cleaned_data=super(UserForm,self).clean()
        password=Cleaned_data.get('password')
        confirmed_password=Cleaned_data.get('confirmed_password')

        if password != confirmed_password:
            raise forms.ValidationError(
                'password does not match!'
            )

