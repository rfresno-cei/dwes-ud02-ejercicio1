from django import forms

from hotelapp.models import Checkin

class CheckinForm(forms.ModelForm):
    class Meta:
        model = Checkin
        fields = "__all__"
        labels = {
            "nhotel": "Nombre del hotel",
            "ncliente": "Nombre del cliente",
            "dni": "DNI",
            "fechaEntrada": "Fecha de entrada",
            "fechaSalida": "Fecha de salida",
            "precio": "Precio"
        }
        widgets = {
            "fechaEntrada": forms.DateInput(attrs={"type":"date"}),
            "fechaSalida": forms.DateInput(attrs={"type":"date"})
        }