from django import forms
from .models import Patient
from .models import CP_LABELS, EXANG_LABELS, FBS_LABELS, RESTECG_LABELS, SEX_LABELS, SLOPE_LABELS, THAL_LABELS


def choices(labels):
    return [(value, label) for value, label in labels.items()]

class PatientForm(forms.ModelForm):
    sex = forms.TypedChoiceField(
        label='Sex',
        choices=choices(SEX_LABELS),
        coerce=int,
        help_text='Used as a model input; choose the patient sex recorded in the dataset.',
    )
    cp = forms.TypedChoiceField(
        label='Chest pain type',
        choices=choices(CP_LABELS),
        coerce=int,
        help_text='Select the closest clinical description.',
    )
    fbs = forms.TypedChoiceField(
        label='Fasting blood sugar',
        choices=choices(FBS_LABELS),
        coerce=int,
        help_text='Whether fasting blood sugar is above 120 mg/dL.',
    )
    restecg = forms.TypedChoiceField(
        label='Resting ECG result',
        choices=choices(RESTECG_LABELS),
        coerce=int,
    )
    exang = forms.TypedChoiceField(
        label='Exercise-induced angina',
        choices=choices(EXANG_LABELS),
        coerce=int,
    )
    slope = forms.TypedChoiceField(
        label='ST segment slope',
        choices=choices(SLOPE_LABELS),
        coerce=int,
        help_text='The slope of the peak exercise ST segment.',
    )
    ca = forms.TypedChoiceField(
        label='Major vessels (fluoroscopy)',
        choices=[(value, f'{value} vessel{"s" if value != 1 else ""} visible') for value in range(4)],
        coerce=int,
    )
    thal = forms.TypedChoiceField(
        label='Thalassemia result',
        choices=choices(THAL_LABELS),
        coerce=int,
    )

    class Meta:
        model = Patient
        exclude = ['prediction', 'created_at']
        labels = {
            'name': 'Patient name',
            'age': 'Age',
            'trestbps': 'Resting blood pressure',
            'chol': 'Serum cholesterol',
            'thalach': 'Maximum heart rate',
            'oldpeak': 'ST depression (oldpeak)',
            'remark': 'Clinical note',
        }
        help_texts = {
            'name': 'Full name or identifier for this patient record.',
            'age': 'Patient age in years.',
            'trestbps': 'Resting blood pressure in mmHg.',
            'chol': 'Serum cholesterol in mg/dL.',
            'thalach': 'Maximum heart rate achieved during exercise.',
            'oldpeak': 'ST depression induced by exercise relative to rest.',
            'remark': 'Optional note for follow-up or clinical context.',
        }
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'e.g. Priya Sharma', 'autocomplete': 'name'}),
            'age': forms.NumberInput(attrs={'min': 1, 'max': 120, 'step': '1'}),
            'trestbps': forms.NumberInput(attrs={'min': 50, 'max': 250, 'step': '1'}),
            'chol': forms.NumberInput(attrs={'min': 50, 'max': 700, 'step': '1'}),
            'thalach': forms.NumberInput(attrs={'min': 40, 'max': 250, 'step': '1'}),
            'oldpeak': forms.NumberInput(attrs={'min': 0, 'max': 10, 'step': '0.1'}),
            'remark': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Add an optional clinical note...'}),
        }
