from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    UpdateView,
)

from .forms import CustomLoginForm, UserEditForm, UserForm
from .models import CustomUser


#Login e Logout
class CustomLoginView(LoginView):
    template_name = 'login/login.html'
    success_url = '/'
    redirect_authenticated_user = True
    authentication_form = CustomLoginForm

class CustomLogoutView(LogoutView):
    next_page = reverse_lazy('login')


#Views de usuarios
class UserListView(LoginRequiredMixin, ListView):
    model = CustomUser
    template_name = 'users/users_list.html'
    context_object_name = 'users'

class UserCreateView(LoginRequiredMixin, CreateView ):
    model = CustomUser
    template_name = 'users/users_create_and_update.html'
    form_class = UserForm
    success_url = reverse_lazy('user-list')

    def form_valid(self, form):
        print("Formulário válido. Criando usuário...")
        return super().form_valid(form)
    
    def form_invalid(self, form):
        print("Formulário inválido:", form.errors)
        return super().form_invalid(form)

    
class UserUpdateView(UpdateView):
    model = CustomUser
    template_name ='users/users_create_and_update.html'
    form_class = UserEditForm
    success_url = reverse_lazy('user-list')

    def form_valid(self, form):
        messages.success(self.request, "Usuário atualizado com sucesso!")
        return super().form_valid(form)
    
class UserDeleteView(DeleteView):
    model = CustomUser
    success_url = reverse_lazy('user-list')
    template_name = 'users/users_delete.html'

    def form_valid(self, form):
        messages.success(self.request, "Usuário excluído com sucesso!")
        return super().form_valid(form)
    
class UserDetailView(DetailView):
    model = CustomUser
    template_name = 'users/user_details.html'
    context_object_name = 'user'

