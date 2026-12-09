from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Student


class RegisterForm(UserCreationForm):
    """Yeni istifadəçi qeydiyyatı üçün forma."""
    email = forms.EmailField(required=True, label="E-poçt ünvanı")
    first_name = forms.CharField(max_length=100, required=True, label="Ad")
    last_name = forms.CharField(max_length=100, required=True, label="Soyad")

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2']


class FeedbackForm(forms.Form):
    """Verilənlər bazasına bağlı olmayan standart Django Form nümunəsi."""
    full_name = forms.CharField(
        max_length=120,
        label="Ad və Soyad",
        widget=forms.TextInput(attrs={'placeholder': 'Məsələn: Yusif İsmayılov'})
    )
    email = forms.EmailField(
        label="E-poçt ünvanı",
        widget=forms.EmailInput(attrs={'placeholder': 'numune@azmiu.edu.az'})
    )
    subject = forms.ChoiceField(
        label="Müraciət mövzusu",
        choices=[
            ('exam', 'İmtahan sessiyası'),
            ('scholarship', 'Təqaüd və GPA'),
            ('technical', 'Portal texniki dəstək'),
        ]
    )
    message = forms.CharField(
        label="Müraciət mətni",
        widget=forms.Textarea(attrs={'rows': 4, 'placeholder': 'Mesajınızı buraya yazın...'})
    )

    def clean_message(self):
        message = self.cleaned_data.get('message', '').strip()
        if len(message) < 10:
            raise forms.ValidationError("Müraciət mətni ən azı 10 simvoldan ibarət olmalıdır.")
        return message


class StudentForm(forms.ModelForm):
    """Student modelinə birbaşa bağlı olan ModelForm nümunəsi."""
    class Meta:
        model = Student
        fields = ['full_name', 'student_id', 'gpa', 'faculty', 'courses', 'is_active']
        widgets = {
            'full_name': forms.TextInput(attrs={'placeholder': 'Tələbənin tam adı'}),
            'student_id': forms.TextInput(attrs={'placeholder': 'Məsələn: AZ202610'}),
            'gpa': forms.NumberInput(attrs={'step': '0.01', 'placeholder': '0.00 - 100.00'}),
            'courses': forms.CheckboxSelectMultiple(),
        }

    def clean_gpa(self):
        gpa = self.cleaned_data.get('gpa')
        if gpa is not None and (gpa < 0 or gpa > 100):
            raise forms.ValidationError("Orta bal (GPA) 0 ilə 100 arasında olmalıdır.")
        return gpa