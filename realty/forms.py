from django import forms
from .models import Application, Property


class PropertyForm(forms.ModelForm):
    class Meta:
        model = Property
        fields = [
            "title",
            "deal_type",
            "property_type",
            "district",
            "address",
            "rooms",
            "area",
            "price",
            "commission_rate",
            "status",
            "image",
            "description",
        ]


class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = [
            "client_name",
            "client_phone",
            "deal_type",
            "property_type",
            "min_rooms",
            "max_budget",
            "property",
            "comment",
        ]