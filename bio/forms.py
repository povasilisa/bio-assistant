"""Формы для работы с организмами."""

from django import forms
from .models import Organism


class OrganismForm(forms.ModelForm):
    """Форма для добавления и редактирования организма."""

    class Meta:
        """Настройки формы."""

        model = Organism
        fields = ['name', 'habitat', 'has_wings', 'has_fur', 'description']
        labels = {
            'name': 'Название организма',
            'habitat': 'Среда обитания',
            'has_wings': 'Есть ли крылья',
            'has_fur': 'Есть ли шерсть',
            'description': 'Описание',
        }

    def clean_name(self):
        """Проверяет, что название содержит минимум 2 символа."""
        name = self.cleaned_data['name']
        if len(name) < 2:
            raise forms.ValidationError(
                'Название должно содержать минимум 2 символа.'
            )
        return name

    def clean_description(self):
        """Проверяет, что описание содержит минимум 10 символов."""
        description = self.cleaned_data['description']
        if len(description) < 10:
            raise forms.ValidationError(
                'Описание должно содержать минимум 10 символов.'
            )
        return description