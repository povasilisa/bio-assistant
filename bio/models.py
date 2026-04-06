"""Модели данных для приложения bio."""

from django.db import models


class Organism(models.Model):
    """Модель организма для хранения биологических признаков."""

    HABITAT_CHOICES = [
        ('water', 'Вода'),
        ('land', 'Суша'),
    ]

    name = models.CharField(max_length=100, verbose_name='Название')
    habitat = models.CharField(
        max_length=20,
        choices=HABITAT_CHOICES,
        verbose_name='Среда обитания'
    )
    has_wings = models.BooleanField(verbose_name='Есть крылья')
    has_fur = models.BooleanField(verbose_name='Есть шерсть')
    description = models.TextField(verbose_name='Описание')

    def __str__(self):
        """Возвращает название организма."""
        return self.name