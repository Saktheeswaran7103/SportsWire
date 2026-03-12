from django import forms
from .models import Post, Comment


class PostForm(forms.ModelForm):
    class Meta:
        model  = Post
        # slug is excluded — auto-generated in model.save()
        fields = ['title', 'category', 'content', 'featured_image', 'published', 'is_breaking']
        widgets = {
            'title':       forms.TextInput(attrs={
                               'class': 'form-control',
                               'placeholder': 'Article title...'
                           }),
            'category':    forms.Select(attrs={'class': 'form-select'}),
            'content':     forms.Textarea(attrs={
                               'class': 'form-control',
                               'rows': 10,
                               'placeholder': 'Write your article here...'
                           }),
            'published':   forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'is_breaking': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class CommentForm(forms.ModelForm):
    class Meta:
        model  = Comment
        fields = ['body']
        widgets = {
            'body': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Share your thoughts...',
            })
        }
