from django.shortcuts import render, get_object_or_404, redirect
from .models import Cliente, Casa
from .forms import ClienteForm, CasaForm

# --- Vistas para Clientes ---

def listar_clientes(request):
    clientes = Cliente.objects.all()
    return render(request, 'listar_clientes.html', {'clientes': clientes})

def detalle_cliente(request, numclie):
    cliente = get_object_or_404(Cliente, numclie=numclie)
    casas_cliente = cliente.casas_adquiridas.all() # Acceder a las casas relacionadas
    return render(request, 'detalle_cliente.html', {'cliente': cliente, 'casas_cliente': casas_cliente})

def crear_cliente(request):
    if request.method == 'POST':
        form = ClienteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('app_clientes:listar_clientes')
    else:
        form = ClienteForm()
    return render(request, 'formulario_cliente.html', {'form': form, 'titulo': 'Registrar Cliente'})

def editar_cliente(request, numclie):
    cliente = get_object_or_404(Cliente, numclie=numclie)
    if request.method == 'POST':
        form = ClienteForm(request.POST, instance=cliente)
        if form.is_valid():
            form.save()
            return redirect('app_clientes:detalle_cliente', numclie=cliente.numclie)
    else:
        form = ClienteForm(instance=cliente)
    return render(request, 'formulario_cliente.html', {'form': form, 'titulo': f'Editar Cliente: {cliente.nombre}'})

def borrar_cliente(request, numclie):
    cliente = get_object_or_404(Cliente, numclie=numclie)
    if request.method == 'POST':
        cliente.delete()
        return redirect('app_clientes:listar_clientes')
    return render(request, 'confirmar_borrar_cliente.html', {'cliente': cliente})

# --- Vistas para Casas ---

def listar_casas(request):
    casas = Casa.objects.all()
    return render(request, 'listar_casas.html', {'casas': casas})

def detalle_casa(request, id_casa):
    casa = get_object_or_404(Casa, id_casa=id_casa)
    return render(request, 'detalle_casa.html', {'casa': casa})

def crear_casa(request):
    if request.method == 'POST':
        form = CasaForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('app_clientes:listar_casas')
    else:
        form = CasaForm()
    return render(request, 'formulario_casa.html', {'form': form, 'titulo': 'Registrar Casa'})

def editar_casa(request, id_casa):
    casa = get_object_or_404(Casa, id_casa=id_casa)
    if request.method == 'POST':
        form = CasaForm(request.POST, request.FILES, instance=casa)
        if form.is_valid():
            form.save()
            return redirect('app_clientes:detalle_casa', id_casa=casa.id_casa)
    else:
        form = CasaForm(instance=casa)
    return render(request, 'formulario_casa.html', {'form': form, 'titulo': f'Editar Casa: {casa.direccion}'})

def borrar_casa(request, id_casa):
    casa = get_object_or_404(Casa, id_casa=id_casa)
    if request.method == 'POST':
        casa.delete()
        return redirect('app_clientes:listar_casas')
    return render(request, 'confirmar_borrar_casa.html', {'casa': casa})
