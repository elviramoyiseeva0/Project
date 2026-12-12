from django import forms
from .models import Pin

def validate_image_url(val):
    if not (val.startswith("http://") or val.startswith("https://")):
        raise forms.ValidationError("Ссылка должна начинаться с http:// или https://")
    
    if not val.lower().endswith((".jpg", ".jpeg", ".png", ".gif", ".webp")):
        raise forms.ValidationError("Ссылка должна вести на картинку (.jpg, .png, .webp и т.д.)")
    
class PinForm(forms.ModelForm):
    class Meta:
        model = Pin
        fields = ["title", "description", "category", "image"]
        widgets = {
        "image": forms.FileInput(),
        }

class PinFormForSearch(forms.Form):
    search = forms.CharField()