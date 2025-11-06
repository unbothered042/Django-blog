from django import forms
from .models import Blog

class PostForm(forms.ModelForm):
    # title = forms.CharField(widget=forms.TextInput(attrs={'class': 'form-control mb-2'}))
    # content = forms.CharField(widget=forms.Textarea(attrs={'class': 'form-control mb-2'}))
    # image = forms.ImageField(widget=forms.FileInput(attrs={'class': 'form-control mb-2'}))
    class Meta:
        model = Blog
        fields = ['title', 'content', 'image']