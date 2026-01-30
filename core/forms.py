from django import forms
from django.contrib.auth.models import User
from .models import Profile, Interview, Question

class UserUpdateForm(forms.ModelForm):
    email = forms.EmailField()

    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name']

class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['bio', 'phone']

class UserRegisterForm(forms.ModelForm):
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput)
    password_confirm = forms.CharField(widget=forms.PasswordInput, label="Confirm Password")
    bio = forms.CharField(widget=forms.Textarea, required=False)
    phone = forms.CharField(required=False)

    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name', 'password']

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        password_confirm = cleaned_data.get("password_confirm")

        if password and password_confirm and password != password_confirm:
            self.add_error('password_confirm', "Passwords do not match")
        return cleaned_data

class InterviewForm(forms.ModelForm):
    class Meta:
        model = Interview
        fields = ['title', 'description', 'category', 'difficulty', 'duration', 'questions']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Enter interview description'}),
            'questions': forms.SelectMultiple(attrs={'class': 'form-select', 'size': '5'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Ensure questions are labeled nicely
        self.fields['questions'].queryset = Question.objects.all()
        # You might want to filter questions based on category later
