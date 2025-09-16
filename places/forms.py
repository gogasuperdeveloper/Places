from django import forms
from .models import Place


class PlaceForm(forms.ModelForm):
    class Meta:
        model = Place
        fields = ['name', 'description', 'location', 'type', 'rating']

        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Назва закладу'}),
            'description': forms.Textarea(attrs={'placeholder': 'Опишіть це місце...', 'rows': 4}),
            'location': forms.TextInput(attrs={'placeholder': 'Адреса або координати'}),
        }

    def clean_rating(self):
        rating = self.cleaned_data['rating']
        if rating < 1 or rating > 5:
            raise forms.ValidationError("Рейтинг має бути від 1 до 5")
        return rating