from django.db import models

class Cliente(models.Model):
    numclie = models.CharField(max_length=10, primary_key=True, unique=True)
    nombre = models.CharField(max_length=50)
    apellido = models.CharField(max_length=50) # Aumentado a 50
    telefono = models.CharField(max_length=20, blank=True, null=True) # Puede ser opcional
    correo = models.EmailField(max_length=50, blank=True, null=True) # Usar EmailField para correos
    direccion_cliente = models.CharField(max_length=100) # Cambiado y aumentado

    def __str__(self):
        return f"{self.nombre} {self.apellido} ({self.numclie})"

    class Meta:
        verbose_name = "Cliente"
        verbose_name_plural = "Clientes"

class Casa(models.Model):
    id_casa = models.CharField(max_length=10, primary_key=True, unique=True)
    direccion = models.CharField(max_length=100)
    ciudad = models.CharField(max_length=50)
    precio = models.DecimalField(max_digits=10, decimal_places=2) # Tipo DECIMAL
    estado = models.CharField(max_length=20)
    habitaciones = models.IntegerField() # Tipo INTEGER
    foto_casa = models.ImageField(upload_to='img_casas/', blank=True, null=True) # Nueva columna para fotos
    fk_id_cliente = models.ForeignKey(Cliente, on_delete=models.SET_NULL, null=True, blank=True, related_name='casas_adquiridas')

    def __str__(self):
        return f"{self.direccion}, {self.ciudad} ({self.id_casa})"

    class Meta:
        verbose_name = "Casa"
        verbose_name_plural = "Casas"