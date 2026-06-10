from django import forms
from .models import CustomUser
from django.core.exceptions import ValidationError
from django.contrib.auth.forms import ReadOnlyPasswordHashField
# from captcha.fields import CaptchaField, CaptchaTextInput
# from captcha.fields import ReCaptchaField

# from captcha.fields import CaptchaField

import re
#=============================================================================================================================================
class UserCreationForm(forms.ModelForm):
    password1 = forms.CharField(label='Password',  
                                widget=forms.PasswordInput( attrs={'data-toggle': 'password1'},),
                                help_text='Password must be at least 6 characters, include at least one number and one letter A-Z')
    password2 = forms.CharField(label='Repeat Password', widget=forms.PasswordInput)
    
    class Meta:
        model = CustomUser
        fields = ['main_img', 'mobile_number', 'email', 'name', 'family', 'branch', 'gender','rank', 'national_id']
    
    def clean_password2(self):
        pass1 = self.cleaned_data['password1']
        pass2 = self.cleaned_data['password2']
        if pass1 and pass2 and pass1 != pass2:
            raise ValidationError('Passwords do not match')
        elif len(pass1) < 6:
            raise ValidationError('Password must be at least 6 characters')

        elif not re.findall('\d', pass1):
            raise ValidationError("Password must contain at least one number")
        elif not re.findall('[A-Z]', pass1):
            raise ValidationError("Password must contain at least one uppercase letter A-Z.")
        # elif not re.findall('[a-z]', pass1):
        #     raise ValidationError("Password must contain at least one lowercase letter a-z.")
    
        return pass2
    
    def clean_national_id(self):
        national_id = self.cleaned_data['national_id']
        if national_id and len(national_id) != 10:
            raise ValidationError('Invalid national ID')
        return national_id
    

    
    
    def save(self, commit=True):
        user = super(UserCreationForm, self).save(commit=False)
        
        user.set_password(self.cleaned_data['password1'])
        if commit:
            user.save()
        return user

#=============================================================================================================================================


class UserChangeForm(forms.ModelForm):
    password = ReadOnlyPasswordHashField(help_text =  "To change password click on this <a href='../password' class='text-info'> link </a>")
    class Meta:
        model = CustomUser
        fields = ['main_img','mobile_number', 'password', 'email', 'name', 'family', 'branch', 'gender', 'national_id', 'is_active', 'rank']
    
    def clean_national_id(self):
        national_id = self.cleaned_data['national_id']
        if national_id and len(national_id) != 10:
            raise ValidationError('Invalid national ID')
        return national_id
    
        
    # def clean_mobile_number(self):
    #     mobile_number = self.cleaned_data['mobile_number']
    #     # mobile_regex = "^09(1[0-9]|3[1-9])-?[0-9]{3}-?[0-9]{4}$"
    #     # mobile_regex = "(\+98|0|98|0098)?([ ]|-|[()]){0,2}9[0-9]([ ]|-|[()]){0,2}(?:[0-9]([ ]|-|[()]){0,2}){8}/"
    #     # print(mobile.is_valid('09160012006'))
    #     if len(mobile_number) != 11:
    #         raise ValidationError('Invalid mobile number')
    #     return mobile_number
    
    def clean_mobile_number(self):
        mobile_number = self.cleaned_data['mobile_number']
        mobile_regex = "^(?:0|98|\+98|\+980|0098|098|00980)?(9\d{9})$"
        if(re.search(mobile_regex, mobile_number)):
            return mobile_number
        raise ValidationError('Invalid mobile number')
#=============================================================================================================================================

class RegisterUserForm(forms.ModelForm):
    password1 = forms.CharField(label='Password', widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Enter password','data-toggle': 'password1' }), help_text='Password must be at least 6 characters, include at least one number and one letter A-Z')
    password2 = forms.CharField(label='Repeat Password', widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Repeat password'}))

    class Meta:
        model = CustomUser
        fields = ['name', 'family', 'mobile_number', ]
        widgets ={
            'mobile_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Mobile', 'autocomplete': 'off'}),
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Name', 'autocomplete': 'off'}),
            'family': forms.TextInput(attrs={'class': 'form-control', 'placeholder': ' Last Name', 'autocomplete': 'off'})
        }
        
    def num_there(self,password):
        return any(i.isdigit() for i in password)
    
    def clean_mobile_number(self):
        mobile_number = self.cleaned_data['mobile_number']
        if len(mobile_number) != 11:
            raise ValidationError('Invalid mobile number')
        return mobile_number
    
    def clean_password2(self):
        pass1 = self.cleaned_data['password1']
        pass2 = self.cleaned_data['password2']
        if pass1 and pass2 and pass1 != pass2:
            raise ValidationError('Passwords do not match')
        elif len(pass1) < 6:
            raise ValidationError('Password must be at least 6 characters')

        elif not re.findall('\d', pass1):
            raise ValidationError("Password must contain at least one number")
        elif not re.findall('[A-Z]', pass1):
            raise ValidationError("Password must contain at least one uppercase letter A-Z.")
        
        return pass2
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password1'])
        self.fields['captcha'].refresh()
        if commit:
            user.save()
        return user
    
#=============================================================================================================================================
class verifyRegisterForm(forms.Form):
    active_code = forms.CharField(label="",
                                error_messages={"required":"This field cannot be empty"},
                                widget = forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter received code'})
                                )
class LoginUserForm(forms.Form):
    mobile_number = forms.CharField(label="Mobile",
                                error_messages={"required":"This field cannot be empty"},
                                widget = forms.TextInput(attrs={'class': 'form-control', 'placeholder': ' Mobile'}))
    password = forms.CharField(label="Password",
                                error_messages={"required":"This field cannot be empty"},
                                widget = forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': ' Password', 'id':'id_password1'}))

class ChangePasswordForm(forms.Form):
    password1 = forms.CharField(label="Password",
                                error_messages={"required":"This field cannot be empty"},
                                widget = forms.PasswordInput(attrs={'class': 'form-control'
                                , 'placeholder': ' Enter new password'}),
                                help_text='Password must be at least 6 characters, include at least one number and one letter A-Z')
    password2 = forms.CharField(label="Repeat Password",
                                error_messages={"required":"This field cannot be empty"},
                                widget = forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': ' Repeat password'}))
    def clean_password2(self):
        pass1 = self.cleaned_data['password1']
        pass2 = self.cleaned_data['password2']
        if pass1 and pass2 and pass1 != pass2:
            raise ValidationError('Passwords do not match')
        elif len(pass1) < 6:
            raise ValidationError('Password must be at least 6 characters')

        elif not re.findall('\d', pass1):
            raise ValidationError("Password must contain at least one number")
        elif not re.findall('[A-Z]', pass1):
            raise ValidationError("Password must contain at least one uppercase letter A-Z.")
        
        return pass2
    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password1'])
        if commit:
            user.save()
        return user
class RememberPasswordForm(forms.Form):
    mobile_number = forms.CharField(label="Mobile",
                                error_messages={"required":"This field cannot be empty"},
                                widget = forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter mobile'}))


class UpdateProfileForm(forms.Form):
    name = forms.CharField(label="First Name", max_length=40,min_length=3, required=False,
                        widget=forms.TextInput(attrs={
                            'class':'form-control','placeholder':'Enter your name', 
                            }))
    
    family = forms.CharField(max_length=70,min_length=3,label="Last Name", required=False,
                            widget=forms.TextInput(attrs={
                            'class':'form-control','placeholder':'Enter your last name',
                            })) 
    
    mobile = forms.CharField(max_length=11, label='Mobile', required=False,
                            widget=forms.TextInput(attrs={
                                'class':'form-control','placeholder':'Enter your mobile number', 
                                'readonly':'readonly'}))
    address = forms.CharField(max_length=170,min_length=3,label="Address", required=False,
                            widget=forms.Textarea(attrs={
                            'class':'form-control','placeholder':'Enter your address','rows':'3',
                            'cols':"4"
                            })) 
    image = forms.ImageField(required=False, label='Profile Image')
    
    
    
