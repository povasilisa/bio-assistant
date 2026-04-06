"""Настройки административной панели для приложения bio."""

from django.contrib import admin
from .models import Organism


admin.site.register(Organism)