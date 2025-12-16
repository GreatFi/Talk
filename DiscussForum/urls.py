# DiscussForum/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('create/', views.create, name='create'),
    path('signup/', views.signup, name='signup'),
    path('login/', views.login_page, name='login'),
    path('profile/', views.profile, name='profile'),
    path('categories/<int:id>/', views.tech, name='tech'),
    path('Logout/', views.Logout_view, name='logout'),
    path('post/<int:id>', views.full_post, name='postdet'),
    path('edit/<int:id>', views.edit_post, name='edit'),
    path('delete/<int:id>', views.delete_post, name='delete'),
    path('edit_comment/<int:id>', views.edit_comment, name='editcomms'),
    path('delete_comment/<int:id>', views.delete_comment, name='deletecomms'),
]

