from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import CustomUser
from django import forms

class UserForm(UserCreationForm):
    
    class Meta:
        model = CustomUser
        fields = 'username', 'password1', 'password2', 'email', 'first_name', 'last_name'
        labels = {
            'username': "Nome de Usuário",
            'password1': "Senha",
            'password2': "Confirmar senha",
            'email': "E-mail",
            'first_name': "Primeiro Nome",
            'last_name': "Sobrenome"
        }

        widgets = {
            'username': forms.TextInput(attrs={
                'class': "form-input flex w-full min-w-0 flex-1 resize-none overflow-hidden rounded-xl text-[#121416] focus:outline-0 focus:ring-0 border-none bg-[#f1f2f4] focus:border-none h-14 placeholder:text-[#6a7681] p-4 text-base font-normal leading-normal",
                'placeholder': "Ex:. jonatas.silva",
            }),
            'email': forms.EmailInput(attrs={
                'placeholder':"Digite seu E-mail",
                'class': "form-input flex w-full min-w-0 flex-1 resize-none overflow-hidden rounded-xl text-[#121416] focus:outline-0 focus:ring-0 border-none bg-[#f1f2f4] focus:border-none h-14 placeholder:text-[#6a7681] p-4 text-base font-normal leading-normal",
            }),
            'first_name': forms.TextInput(attrs={
                'placeholder': "Primeiro Nome",
                'class': "form-input flex w-full min-w-0 flex-1 resize-none overflow-hidden rounded-xl text-[#121416] focus:outline-0 focus:ring-0 border-none bg-[#f1f2f4] focus:border-none h-14 placeholder:text-[#6a7681] p-4 text-base font-normal leading-normal",
            }),
            'last_name': forms.TextInput(attrs={
                'placeholder': "Sobrenome",
                'class': "form-input flex w-full min-w-0 flex-1 resize-none overflow-hidden rounded-xl text-[#121416] focus:outline-0 focus:ring-0 border-none bg-[#f1f2f4] focus:border-none h-14 placeholder:text-[#6a7681] p-4 text-base font-normal leading-normal",
            })
        }


class CustomLoginForm(AuthenticationForm):
    username = forms.CharField(
        widget=forms.TextInput(attrs={
            "placeholder": "Username",
            "class": "form-input flex w-full min-w-0 flex-1 resize-none overflow-hidden rounded-xl text-[#111518] focus:outline-0 focus:ring-0 border-none bg-[#f0f2f5] focus:border-none h-14 placeholder:text-[#60768a] p-4 text-base font-normal leading-normal",
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            "placeholder": "Password",
            "class": "form-input flex w-full min-w-0 flex-1 resize-none overflow-hidden rounded-xl text-[#111518] focus:outline-0 focus:ring-0 border-none bg-[#f0f2f5] focus:border-none h-14 placeholder:text-[#60768a] p-4 text-base font-normal leading-normal",
        })
    )

