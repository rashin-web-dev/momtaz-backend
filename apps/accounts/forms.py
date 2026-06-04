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
    # def __init__(self, *args, **kwargs):
    #     self.request = kwargs.pop('request', None)
    #     super(UserCreationForm, self).__init__(*args, **kwargs)
        # self.fields["mobile_number"].queryset = CustomUser.objects.filter(user=self.request)
        # self.request.session['user_session'] = {
        #         'mobile_number':self.fields["mobile_number"].queryset,
        #     }
    password1 = forms.CharField(label='رمزکاربر',  
                                widget=forms.PasswordInput( attrs={'data-toggle': 'password1'},),
                                help_text='طول رمز عبور باید حداقل 6 کارکترشامل حداقل یک عدد وحداقل یک حرف بزرگ A-Z باشد')
    password2 = forms.CharField(label='تکرار رمز', widget=forms.PasswordInput)
    class Metta:
        model = CustomUser
        fields = ['main_img', 'mobile_number', 'email', 'name', 'family', 'branch', 'gender','rank', 'national_id']
    

            
    def clean_password2(self):
        pass1 = self.cleaned_data['password1']
        pass2 = self.cleaned_data['password2']
        if pass1 and pass2 and pass1 != pass2:
            raise ValidationError('رمزعبور وتکرار آن باهم مغایرت دارند')
        elif len(pass1) < 6:
            raise ValidationError('رمز باید حداقل شش کارکتر باشد.')

        elif not re.findall('\d', pass1):
            raise ValidationError("رمز شما باید شامل حداقل یک عدد باشد.")
        elif not re.findall('[A-Z]', pass1):
            raise ValidationError("رمز شمابایدشامل حداقل یک حرف بزرگ A-Z باشد.")
        # elif not re.findall('[a-z]', pass1):
        #     raise ValidationError("رمز شماباید شامل حداقل یک حرف کوچک a-z باشد.")
    
        return pass2
    
    def clean_mobile_number(self):
        mobile_number = self.cleaned_data['mobile_number']
        # mobile_regex = "^09(1[0-9]|3[1-9])-?[0-9]{3}-?[0-9]{4}$"
        # mobile_regex = "(\+98|0|98|0098)?([ ]|-|[()]){0,2}9[0-9]([ ]|-|[()]){0,2}(?:[0-9]([ ]|-|[()]){0,2}){8}/"
        # print(mobile.is_valid('09160012006'))
        
        if len(mobile_number) != 11:
            raise ValidationError('شماره موبایل صحیح نمی باشد')
        
        return mobile_number
        
    def clean_national_id(self):
        national_id = self.cleaned_data['national_id']
        if national_id and len(national_id) != 10:
            raise ValidationError('کدملی صحیح نمی باشد')
        return national_id
    

    
    
    def save(self, commit=True):
        user = super(UserCreationForm, self).save(commit=False)
        
        user.set_password(self.cleaned_data['password1'])
        if commit:
            user.save()
        return user

#=============================================================================================================================================


class UserChangeForm(forms.ModelForm):
    password = ReadOnlyPasswordHashField(help_text =  "برای تغییر رمز عبور روی این <a href='../password' class='text-info'> لینک </a>کلیک کنید ")
    class Metta:
        model = CustomUser
        fields = ['main_img','mobile_number', 'password', 'email', 'name', 'family', 'branch', 'gender', 'national_id', 'is_active', 'rank']
    
    def clean_national_id(self):
        national_id = self.cleaned_data['national_id']
        if national_id and len(national_id) != 10:
            raise ValidationError('کدملی صحیح نمی باشد')
        return national_id
    
        
    # def clean_mobile_number(self):
    #     mobile_number = self.cleaned_data['mobile_number']
    #     # mobile_regex = "^09(1[0-9]|3[1-9])-?[0-9]{3}-?[0-9]{4}$"
    #     # mobile_regex = "(\+98|0|98|0098)?([ ]|-|[()]){0,2}9[0-9]([ ]|-|[()]){0,2}(?:[0-9]([ ]|-|[()]){0,2}){8}/"
    #     # print(mobile.is_valid('09160012006'))
    #     if len(mobile_number) != 11:
    #         raise ValidationError('شماره موبایل صحیح نمی باشد')
    #     return mobile_number
    
    def clean_mobile_number(self):
        mobile_number = self.cleaned_data['mobile_number']
        mobile_regex = "^(?:0|98|\+98|\+980|0098|098|00980)?(9\d{9})$"
        if(re.search(mobile_regex, mobile_number)):
            return mobile_number
        raise ValidationError('شماره موبایل صحیح نمی باشد')
#=============================================================================================================================================

class RegisterUserForm(forms.ModelForm):
    password1 = forms.CharField(label='رمزعبور', widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'رمزعبور راواردکنید','data-toggle': 'password1' }), help_text='طول رمز عبور باید حداقل 6 کارکترشامل حداقل یک عدد وحداقل یک حرف بزرگ A-Z وحداقل یک حرف کوچکa-z باشد')
    password2 = forms.CharField(label='تکرار رمز عبور', widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'تکرار رمز عبورراواردکنید'}))

    # captcha = CaptchaField()
    class Meta:
        model = CustomUser
        fields = ['name', 'family', 'mobile_number', ]
        widgets ={
            'mobile_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': ' موبایل', 'autocomplete': 'off'}),
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'نام', 'autocomplete': 'off'}),
            'family': forms.TextInput(attrs={'class': 'form-control', 'placeholder': ' نام خانوادگی', 'autocomplete': 'off'})
        }
        
    def num_there(self,password):
        return any(i.isdigit() for i in password)
    
    def clean_mobile_number(self):
        mobile_number = self.cleaned_data['mobile_number']
        # mobile_regex = "^09(1[0-9]|3[1-9])-?[0-9]{3}-?[0-9]{4}$"
        # mobile_regex = "(\+98|0|98|0098)?([ ]|-|[()]){0,2}9[0-9]([ ]|-|[()]){0,2}(?:[0-9]([ ]|-|[()]){0,2}){8}/"
        # print(mobile.is_valid('09160012006'))
        if len(mobile_number) != 11:
            raise ValidationError('شماره موبایل صحیح نمی باشد')
        return mobile_number
    
    
    def clean_password2(self):
        pass1 = self.cleaned_data['password1']
        pass2 = self.cleaned_data['password2']
        if pass1 and pass2 and pass1 != pass2:
            raise ValidationError('رمزعبور وتکرار آن باهم مغایرت دارند')
        elif len(pass1) < 6:
            raise ValidationError('رمز باید حداقل شش کارکتر باشد.')

        elif not re.findall('\d', pass1):
            raise ValidationError("رمز شما باید شامل حداقل یک عدد باشد.")
        elif not re.findall('[A-Z]', pass1):
            raise ValidationError("رمز شمابایدشامل حداقل یک حرف بزرگ A-Z باشد.")
        # elif not re.findall('[a-z]', pass1):
        #     raise ValidationError("رمز شماباید شامل حداقل یک حرف کوچک a-z باشد.")
    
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
                                error_messages={"required":"این فیلد نمی تواند خالی باشد"},
                                widget = forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'کد دریافتی راواردکنید'})
                                )
#=============================================================================================================================================
class LoginUserForm(forms.Form):
    mobile_number = forms.CharField(label="موبایل",
                                error_messages={"required":"این فیلد نمی تواند خالی باشد"},
                                widget = forms.TextInput(attrs={'class': 'form-control', 'placeholder': ' موبایل'})
                                )
    password = forms.CharField(label="رمز عبور",
                                error_messages={"required":"این فیلد نمی تواند خالی باشد"},
                                widget = forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': ' رمز عبور', 'id':'id_password1'})
                                )

#=============================================================================================================================================
class ChangePasswordForm(forms.Form):
    password1 = forms.CharField(label="رمز عبور",
                                error_messages={"required":"این فیلد نمی تواند خالی باشد"},
                                widget = forms.PasswordInput(attrs={'class': 'form-control'
                                , 'placeholder': ' رمز جدیدراواردکنید'}),
                                help_text='طول رمز عبور باید حداقل 6 کارکترشامل حداقل یک عدد وحداقل یک حرف بزرگ A-Z وحداقل یک حرف کوچکa-z باشد')
    password2 = forms.CharField(label="تکرار رمز عبور",
                                error_messages={"required":"این فیلد نمی تواند خالی باشد"},
                                widget = forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'تکرار رمز راوارد کنید'}))
    def clean_password2(self):
        pass1 = self.cleaned_data['password1']
        pass2 = self.cleaned_data['password2']
        if pass1 and pass2 and pass1 != pass2:
            raise ValidationError('رمزعبور وتکرار آن باهم مغایرت دارند')
        elif len(pass1) < 6:
            raise ValidationError('رمز باید حداقل شش کارکتر باشد.')

        elif not re.findall('\d', pass1):
            raise ValidationError("رمز شما باید شامل حداقل یک عدد باشد.")
        elif not re.findall('[A-Z]', pass1):
            raise ValidationError("رمز شمابایدشامل حداقل یک حرف بزرگ A-Z باشد.")
        # elif not re.findall('[a-z]', pass1):
        #     raise ValidationError("رمز شماباید شامل حداقل یک حرف کوچک a-z باشد.")
    
        return pass2
    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password1'])
        if commit:
            user.save()
        return user
#=============================================================================================================================================

class RememberPasswordForm(forms.Form):
    mobile_number = forms.CharField(label="موبایل",
                                error_messages={"required":"این فیلد نمی تواند خالی باشد"},
                                widget = forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'موبایل راواردکنید'})
                                )


#=============================================================================================================================================
class UpdateProfileForm(forms.Form):
    name = forms.CharField(label="نام", max_length=40,min_length=3, required=False,
                        widget=forms.TextInput(attrs={
                            'class':'form-control','placeholder':'نام خود را اینجا بنویسید', 
                            }))
    
    family = forms.CharField(max_length=70,min_length=3,label="نام خانوادگی", required=False,
                            widget=forms.TextInput(attrs={
                            'class':'form-control','placeholder':'نام خانوادگی رااینجا بنویسید',
                            })) 
    
    mobile = forms.CharField(max_length=11, label='موبایل', required=False,
                            widget=forms.TextInput(attrs={
                                'class':'form-control','placeholder':'شماره موبایل خود رااینجا بنویسید', 
                                'readonly':'readonly'}))
    address = forms.CharField(max_length=170,min_length=3,label="آدرس", required=False,
                            widget=forms.Textarea(attrs={
                            'class':'form-control','placeholder':'آدرس رااینجا بنویسید','rows':'3',
                            'cols':"4"
                            })) 
    image = forms.ImageField(required=False, label='تصویر پروفایل')
    
    
    
