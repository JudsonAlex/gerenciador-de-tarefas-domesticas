from django.urls import path

from . import views

urlpatterns = [
    path('', views.UserListView.as_view(), name='user-list'),
    path('create/', views.UserCreateView.as_view(), name='user-create'),
    path('login/', views.CustomLoginView.as_view(), name='login'),
    path('logout/', views.CustomLogoutView.as_view(), name='logout'),
    path('<int:pk>/edit/', views.UserUpdateView.as_view(), name='user-edit'),
    path('<int:pk>/delete/', views.UserDeleteView.as_view(), name='user-delete'),
    path('<int:pk>/detail/', views.UserDetailView.as_view(), name='user-details')
    
]
