"""URL-маршруты для приложения bio."""

from django.urls import path
from . import views


urlpatterns = [
    path('', views.home, name='home'),
    path('organisms/', views.organism_list, name='organism_list'),
    path('organisms/<int:organism_id>/', views.organism_detail, name='organism_detail'),
    path('organisms/<int:organism_id>/edit/', views.edit_organism, name='edit_organism'),
    path('organisms/<int:organism_id>/delete/', views.delete_organism, name='delete_organism'),
    path('add/', views.add_organism, name='add_organism'),
    path('test/', views.test_view, name='test_view'),
]