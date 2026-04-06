# pylint: disable=too-many-locals, too-many-branches

"""Представления приложения bio."""

from django.shortcuts import get_object_or_404, redirect, render
from .forms import OrganismForm
from .models import Organism


def home(request):
    """Отображает главную страницу приложения."""
    count = Organism.objects.count()
    return render(request, 'home.html', {'count': count})


def organism_list(request):
    """Отображает список всех организмов."""
    organisms = Organism.objects.all()
    return render(request, 'list.html', {'organisms': organisms})


def organism_detail(request, organism_id):
    """Отображает подробную информацию об организме."""
    organism = get_object_or_404(Organism, id=organism_id)
    return render(request, 'detail.html', {'organism': organism})


def add_organism(request):
    """Добавляет новый организм через форму."""
    if request.method == 'POST':
        form = OrganismForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('organism_list')
    else:
        form = OrganismForm()

    return render(request, 'add_organism.html', {'form': form})


def edit_organism(request, organism_id):
    """Редактирует существующий организм."""
    organism = get_object_or_404(Organism, id=organism_id)

    if request.method == 'POST':
        form = OrganismForm(request.POST, instance=organism)
        if form.is_valid():
            form.save()
            return redirect('organism_detail', organism_id=organism.id)
    else:
        form = OrganismForm(instance=organism)

    return render(
        request,
        'edit_organism.html',
        {'form': form, 'organism': organism}
    )


def delete_organism(request, organism_id):
    """Удаляет выбранный организм после подтверждения."""
    organism = get_object_or_404(Organism, id=organism_id)

    if request.method == 'POST':
        organism.delete()
        return redirect('organism_list')

    return render(request, 'delete_organism.html', {'organism': organism})


def test_view(request):
    """Определяет организм по выбранным признакам."""
    result = None
    message = None

    if request.method == 'POST':
        habitat = request.POST.get('habitat')
        has_wings = request.POST.get('has_wings') == 'on'
        has_fur = request.POST.get('has_fur') == 'on'

        for organism in Organism.objects.all():
            if (
                organism.habitat == habitat and
                organism.has_wings == has_wings and
                organism.has_fur == has_fur
            ):
                result = organism
                break

        if result is None:
            message = 'Организм не найден. Попробуйте изменить признаки.'

    return render(
        request,
        'test.html',
        {'result': result, 'message': message}
    )