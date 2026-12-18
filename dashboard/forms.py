import datetime as dt
from django import forms
from .models import Profile, Habit, INTEREST_CHOICES
class ProfileForm(forms.ModelForm):
    interests = forms.MultipleChoiceField(choices=INTEREST_CHOICES, widget=forms.CheckboxSelectMultiple, required=False)
    birth_date = forms.DateField(widget=forms.DateInput(attrs={'type':'date'}), required=False)
    class Meta:
        model = Profile
        fields = ('birth_date','interests')
    def clean_birth_date(self):
        bd = self.cleaned_data.get('birth_date')
        if bd and bd > dt.date.today():
            raise forms.ValidationError('Дата не может быть в будущем.')
        return bd
class HabitForm(forms.ModelForm):
    class Meta:
        model = Habit
        fields = ('title','icon')