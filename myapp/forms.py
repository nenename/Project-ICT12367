from django import forms
from .models import Medicine

class MedicineForm(forms.ModelForm):
    class Meta:
        model = Medicine
        fields = '__all__'
        widgets = {
            'med_code':    forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'เช่น MED-00001'}),
            'name':        forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'ชื่อยา'}),
            'category':    forms.Select(attrs={'class': 'form-select'}),
            'unit':        forms.Select(attrs={'class': 'form-select'}),
            'stock':       forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'price':       forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'step': '0.01'}),
            'supplier':    forms.TextInput(attrs={'class': 'form-control'}),
            'expire_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'status':      forms.Select(attrs={'class': 'form-select'}),
            'note':        forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }
