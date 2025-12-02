from django.urls import path
from .views import home_page, add_comment, login_page, register_page, add_post_view, profile_page, logout_view

urlpatterns = [
    path('', home_page, name='home'),
    path('login/', login_page, name='login'),
    path('register/', register_page, name='register'),
    path('add_post/', add_post_view, name='add_post'),
    path('profile/', profile_page, name='profile'),
    path('logout/', logout_view, name='logout'),
    path('add-comment/<int:id>/', add_comment, name='add_comment'),
]