from django import forms

class CalorieForm(forms.Form):
    name = forms.CharField(max_length=100, label="Food Name")
    calories = forms.IntegerField(min_value=0, label="Calories")
