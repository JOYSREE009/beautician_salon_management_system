from django import forms
from salon.models.schedule import Schedule

class ScheduleForm(forms.ModelForm):
    class Meta:
        model = Schedule
        fields = ['beautician', 'AvailableDate', 'StartTime', 'EndTime', 'ShiftTime']
        widgets = {
            'beautician': forms.Select(),
            'AvailableDate': forms.DateInput(attrs={'type': 'date'}),
            'StartTime': forms.TimeInput(attrs={'type': 'time'}),
            'EndTime': forms.TimeInput(attrs={'type': 'time'}),
            'ShiftTime': forms.TextInput(attrs={'placeholder': 'Morning, Evening, etc.'}),
        }
