from django.forms import ModelForm
from .models import CustomUser, Post

class RegisterForm(ModelForm):
    class Meta:
        model = CustomUser
        fields = ('username', 'first_name', 'last_name', 'phone_number', 'avatar', 'password')

class AddPostForm(ModelForm):
    class Meta:
        model = Post
        fields = ('title', 'image')