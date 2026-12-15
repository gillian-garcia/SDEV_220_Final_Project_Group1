from django import forms
from .models import Cat, Diet, Medication, MedicalHistory

class CatForm(forms.ModelForm):
    class Meta:
        model = Cat
        fields = ['name', 'age', 'breed', 'photo', 'personality_type', 'status']

class DietForm(forms.ModelForm):
    class Meta:
        model = Diet
        fields = ['food_type', 'frequency', 'food_restrictions']

class MedicationForm(forms.ModelForm):
    class Meta:
        model = Medication
        fields = ['med_name', 'dose', 'frequency', 'active']

class MedicalHistoryForm(forms.ModelForm):
    class Meta:
        model = MedicalHistory
        fields = ['date', 'medical_procedure', 'notes']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
        }

