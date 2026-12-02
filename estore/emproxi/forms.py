from django import forms
from django.contrib.auth.forms import UserCreationForm, UserChangeForm,  SetPasswordForm
from django.contrib.auth.models import User
from .models import Profile

# ----- User Update Password Form ----- #
class UpdatePasswordForm(SetPasswordForm):
    class Meta:
        model = User
        fields = ['new_password1', 'new_password2',]
    
    def __init__(self,*args,**kwargs):
        super(UpdatePasswordForm, self).__init__(*args, **kwargs)
            
        self.fields['new_password1'].widget.attrs['class'] = 'form-control'
        self.fields['new_password1'].widget.attrs['placeholder'] = 'password'
        self.fields['new_password1'].label=""
            
        self.fields['new_password2'].widget.attrs['class'] = 'form-control'
        self.fields['new_password2'].widget.attrs['placeholder'] = 'password confirm'
        self.fields['new_password2'].label=""
    

# ------ User Update Form ----- #
class UserUpdateForm(UserChangeForm):
    # ----- Hide the password stuff
    password = None
    email = forms.EmailField(label="", widget=forms.TextInput(attrs={'class':'form-control','placeholder': 'Email'}), required=False)
    first_name = forms.CharField(label="",max_length=100, widget=forms.TextInput(attrs={'class':'form-control','placeholder': 'First name'}), required=False)
    last_name = forms.CharField(label="",max_length=100, widget=forms.TextInput(attrs={'class':'form-control','placeholder': 'last name'}), required=False)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name',]
    
    def __init__(self,*args,**kwargs):
        super(UserUpdateForm, self).__init__(*args, **kwargs)
    
        self.fields['username'].widget.attrs['class'] = 'form-control'
        self.fields['username'].widget.attrs['placeholder'] = 'username'
        self.fields['username'].label=""


# ------ User Signup Form ----- #
class SignupForm(UserCreationForm):
    email = forms.EmailField(label="", widget=forms.TextInput(attrs={'class':'form-control','placeholder': 'Email'}))
    first_name = forms.CharField(label="",max_length=100, widget=forms.TextInput(attrs={'class':'form-control','placeholder': 'First name'}))
    last_name = forms.CharField(label="",max_length=100, widget=forms.TextInput(attrs={'class':'form-control','placeholder': 'last name'}))

    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name', 'password1', 'password2',]

    def __init__(self,*args,**kwargs):
        super(SignupForm, self).__init__(*args, **kwargs)

        self.fields['username'].widget.attrs['class'] = 'form-control'
        self.fields['username'].widget.attrs['placeholder'] = 'username'
        self.fields['username'].label=""
        
        self.fields['password1'].widget.attrs['class'] = 'form-control'
        self.fields['password1'].widget.attrs['placeholder'] = 'password'
        self.fields['password1'].label=""
        
        self.fields['password2'].widget.attrs['class'] = 'form-control'
        self.fields['password2'].widget.attrs['placeholder'] = 'password confirm'
        self.fields['password2'].label=""

    

class UserInfoForm(forms.ModelForm):
    Phone = forms.CharField(label="", widget=forms.TextInput(attrs={'class': 'form-control','placeholder': 'phone'}), required=False)
    address1 = forms.CharField(label="", widget=forms.TextInput(attrs={'class': 'form-control','placeholder': 'address1'}), required=False)
    address2 = forms.CharField(label="", widget=forms.TextInput(attrs={'class': 'form-control','placeholder': 'address2'}), required=False)
    city = forms.CharField(label="", widget=forms.TextInput(attrs={'class': 'form-control','placeholder': 'city'}), required=False)
    state = forms.CharField(label="", widget=forms.TextInput(attrs={'class': 'form-control','placeholder': 'state'}), required=False)
    zipcode = forms.CharField(label="", widget=forms.TextInput(attrs={'class': 'form-control','placeholder': 'zipcode'}), required=False)
    country = forms.CharField(label="", widget=forms.TextInput(attrs={'class': 'form-control','placeholder': 'country'}), required=False)


    class Meta:
        model =Profile
        fields = ['Phone', 'address1', 'address2', 'city', 'state', 'zipcode', 'country']

