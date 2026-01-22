# from django import forms
# from .models import Address

# class AddressForm(forms.ModelForm):
#     class Meta:
#         model = Address
#         fields = ['name', 'street', 'city']


from django import forms
from .models import Address

class AddressForm(forms.ModelForm):
    class Meta:
        model = Address
        fields = [ 'name', 'street', 'city']
        # Apply Tailwind classes directly using widgets
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'w-full border border-gray-300 rounded px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-400',
                'placeholder': 'Enter name'
            }),
            'street': forms.TextInput(attrs={
                'class': 'w-full border border-gray-300 rounded px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-400',
                'placeholder': 'Enter street'
            }),
            'city': forms.TextInput(attrs={
                'class': 'w-full border border-gray-300 rounded px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-400',
                'placeholder': 'Enter city'
            }),
        }


# form.py is created for Address model with fields name, street, and city. 
#
'''

Forms.py is a file inside your Django app.

It is used to create forms for your models (database tables) or custom forms.

Forms are used to collect user input from HTML pages.

Think of it as a bridge between your database and your HTML form.

2️⃣ Why we use forms.py

Instead of manually writing HTML <input> tags for every field, Django automatically generates forms for you.

Benefits:

Validates user input automatically

Saves data to the database easily

Keeps code clean
2️⃣ Why we use forms.py

Instead of manually writing HTML <input> tags for every field, Django automatically generates forms for you.
'''