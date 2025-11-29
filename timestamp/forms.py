from django import forms


class WordForm(forms.Form):
    text = forms.CharField(label="Enter a word", max_length=100)
