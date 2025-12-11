from django import forms
from tinymce.widgets import TinyMCE
from newspaper.models import Post


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = [
            "title",
            "content",
            "featured_image",
            "tag",
            "category",
            "status",
            "author",
            "is_breaking_news",
        ]
        widgets = {
            "title": forms.TextInput(attrs={"class": "form-control"}),
            #   "content":forms.Textarea(attrs={"class":"form-control","rows":5}),
            "content": TinyMCE(
                attrs={
                    "class": "form-control",
                    "placehodler": "Enter teh content of the post",
                },
                mce_attrs={
                    "height": 500,
                },
            ),
            "featured_image": forms.ClearableFileInput(attrs={"class": "form-control"}),
            "tag": forms.SelectMultiple(attrs={"class": "form-control"}),
            "category": forms.Select(attrs={"class": "form-control"}),
            "status": forms.Select(attrs={"class": "form-control"}),
            "author": forms.Select(attrs={"class": "form-control"}),
            "published_at": forms.DateTimeInput(
                attrs={"class": "form-control", "type": "date"}
            ),
            "is_breaking_news": forms.CheckboxInput(
                attrs={"class": "form-check-input"}
            ),
        }
