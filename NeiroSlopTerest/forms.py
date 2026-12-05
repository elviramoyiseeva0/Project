from django import forms
from .models import Pin

class PinForm(forms.ModelForm):
    class Meta:
        model = Pin
        fields = ["title", "description", "image_url"]

class PinFormForSearch(forms.Form):
    search = forms.CharField()