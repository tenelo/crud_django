from django.contrib import admin
from django.urls import path, include
from . import views

# Définition des patterns d'URLs pour l'application employes
urlpatterns = [
    # URL racine : liste de tous les employés
    # Exemple : /employes/ ou /
    path('', views.list_employe2, name='list_employe2'),
    path('ajouter/', views.ajouter_employe2, name='ajouter_employe2'),
    path('modifier2/<int:id>/', views.modifier_employe2, name='modifier_employe2'),
    path('supprimer2/<int:id>/', views.supprimer_employe2, name='supprimer_employe2'),

    # URL pour voir les détails d'un employé spécifique
    # Exemple : /employes/detail/5/
    path('detail/<int:employee_id>/', views.detail_employee, name='detail_employee'),

    # URL pour ajouter un nouvel employé
    # Exemple : /employes/ajouter/
    path('ajouter/', views.add_employee, name='add_employee'),

    # URL pour modifier un employé existant
    # Exemple : /employes/modifier/5/
    path('modifier/<int:employee_id>/', views.edit_employee, name='edit_employee'),

    # URL pour supprimer un employé
    # Exemple : /employes/supprimer/5/
    path('supprimer/<int:employee_id>/', views.delete_employee, name='delete_employee'),

    # URL pour la liste des postes (bonus)
    # Exemple : /employes/postes/
    path('postes/', views.list_postes, name='list_postes'),


]
