from django import forms

class qrform(forms.Form):
    text_input=forms.CharField(
        label="Enter the URL",
        widget=forms.TextInput(attrs={'class': 'form-control','style':'border: 3px inset #ccc;'})
    )