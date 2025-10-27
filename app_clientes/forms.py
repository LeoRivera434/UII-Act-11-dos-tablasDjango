from django import forms
from .models import Cliente, Casa

class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = ['numclie', 'nombre', 'apellido', 'telefono', 'correo', 'direccion_cliente']
        # Widgets para mejor UX
        widgets = {
            'numclie': forms.TextInput(attrs={'placeholder': 'Ej: CLIE001'}),
            'nombre': forms.TextInput(attrs={'placeholder': 'Ej: Juan'}),
            'apellido': forms.TextInput(attrs={'placeholder': 'Ej: Pérez'}),
            'telefono': forms.TextInput(attrs={'placeholder': 'Ej: +34 123 456 789'}),
            'correo': forms.EmailInput(attrs={'placeholder': 'Ej: juan.perez@example.com'}),
            'direccion_cliente': forms.TextInput(attrs={'placeholder': 'Ej: Calle Falsa 123'}),
        }

class CasaForm(forms.ModelForm):
    class Meta:
        model = Casa
        fields = ['id_casa', 'direccion', 'ciudad', 'precio', 'estado', 'habitaciones', 'foto_casa', 'fk_id_cliente']
        # Widgets para mejor UX
        widgets = {
            'id_casa': forms.TextInput(attrs={'placeholder': 'Ej: CASA001'}),
            'direccion': forms.TextInput(attrs={'placeholder': 'Ej: Av. Principal 456'}),
            'ciudad': forms.TextInput(attrs={'placeholder': 'Ej: Madrid'}),
            'precio': forms.NumberInput(attrs={'placeholder': 'Ej: 250000.00'}),
            'estado': forms.Select(choices=[('Disponible', 'Disponible'), ('Vendida', 'Vendida'), ('Alquilada', 'Alquilada')]),
            'habitaciones': forms.NumberInput(attrs={'placeholder': 'Ej: 3'}),
            # fk_id_cliente se gestiona con un select automáticamente
        }