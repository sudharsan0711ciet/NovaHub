from django import forms
from .models import Borrow


class BorrowForm(forms.ModelForm):

    class Meta:
        model = Borrow
        fields = [
            "resource",
            "return_date",
        ]

        widgets = {
            "return_date": forms.DateInput(
                attrs={
                    "type": "date"
                }
            )
        }