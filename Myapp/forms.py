from django import forms
from .models import Employee
import re

class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = '__all__'

   
    def clean_first_name(self):
        first_name = self.cleaned_data.get('first_name')
        if not re.match("^[A-Za-z]+$", first_name):
            raise forms.ValidationError("Please enter only characters in First Name.")
        return first_name

   
    def clean_last_name(self):
        last_name = self.cleaned_data.get('last_name')
        if not re.match("^[A-Za-z]+$", last_name):
            raise forms.ValidationError("Only letters allowed in Last Name.")
        return last_name

    def clean_email(self):
        email = self.cleaned_data.get('email')
        pattern = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'
        if not re.match(pattern, email):
            raise forms.ValidationError("Please enter a valid email address.")

        if Employee.objects.filter(email=email).exists():
            raise forms.ValidationError("This email is already registered.")
        return email

  
    def clean_city(self):
        city = self.cleaned_data.get('city')
        if not city or not city.replace(' ', '').isalpha():
            raise forms.ValidationError("Only letters allowed in City.")
        return city

    def clean_address(self):
        address = self.cleaned_data.get('address')  
        if not address or len(address.strip()) < 3:
            raise forms.ValidationError("Please enter a valid address.")
        return address
