
from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Avg, Count
from django.core.paginator import Paginator

from .forms import EmployeForm
from .models import Employes, Postes




def list_employe2(request):
    employes = Employes.objects.all()
    context = {'employe':employes}
    return render(request, 'employes/liste_employe2.html', context)

def ajouter_employe2(request):
    form = EmployeForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('list_employe2')  # ✅ NOM D'URL, pas chemin
    return render(request, 'employes/formulaire2.html', {'form': form})


def modifier_employe2(request,id):
    employe = get_object_or_404(Employes ,id=id)
    form = EmployeForm(request.POST or None, instance=employe)
    if form.is_valid():
        form.save()
        return redirect('list_employe2')
    return render(request, 'employes/formulaire2.html', {'form': form})

def supprimer_employe2(request, id):
    employe = get_object_or_404(Employes ,id = id)
    if request.method == 'POST':
        employe.delete()
        return redirect('list_employe2')
    return render(request, 'employes/confirmer_suppression2.html', {'employe': employe})



def list_employees(request):
    """
    Vue pour afficher la liste de tous les employés

    Cette vue récupère tous les employés de la base de données,
    applique un filtre optionnel par poste et affiche les statistiques.
    """

    # Récupération de tous les employés avec leurs postes associés
    # select_related('poste_id') : optimisation qui fait une jointure SQL
    # pour éviter les requêtes multiples (N+1 problem)
    # IMPORTANT: utiliser 'poste_id' (nom du champ) et non 'poste'
    employes = Employes.objects.select_related('poste_id').all()

    # Gestion du filtre par poste (optionnel)
    # Récupère le paramètre GET 'poste_filter' depuis l'URL
    poste_filter = request.GET.get('poste_filter')
    if poste_filter:
        # Filtre les employés selon le poste sélectionné
        employes = employes.filter(poste_id=poste_filter)

    # Récupération de tous les postes pour le dropdown de filtre
    postes = Postes.objects.all()

    # Calcul du salaire moyen de tous les employés
    # aggregate() : fonction d'agrégation qui calcule une valeur sur l'ensemble
    # Avg('salaire') : calcule la moyenne de la colonne salaire
    salaire_moyen = Employes.objects.aggregate(Avg('salaire'))['salaire__avg'] or 0

    # Pagination : divise la liste en plusieurs pages
    # Paginator(queryset, nombre_par_page)
    paginator = Paginator(employes, 20)  # 20 employés par page
    page_number = request.GET.get('page')  # Numéro de page depuis l'URL
    employes_page = paginator.get_page(page_number)

    # Contexte : données à envoyer au template
    context = {
        'employes': employes_page,  # Liste paginée des employés
        'postes': postes,  # Liste de tous les postes
        'salaire_moyen': salaire_moyen,  # Salaire moyen calculé
    }

    # Rendu du template avec le contexte
    return render(request, 'employes/liste_employes.html', context)


def detail_employee(request, employee_id):
    """
    Vue pour afficher les détails d'un employé spécifique

    Args:
        employee_id (int): ID de l'employé à afficher
    """

    # get_object_or_404 : récupère l'objet ou retourne une erreur 404
    # Plus sûr que .get() qui lève une exception
    employe = get_object_or_404(Employes, id=employee_id)

    # Contexte minimal pour la page de détail
    context = {
        'employe': employe,
    }

    return render(request, 'employes/detail_employe.html', context)


def add_employee(request):
    """
    Vue pour ajouter un nouvel employé

    Gère à la fois l'affichage du formulaire (GET)
    et le traitement des données (POST)
    """

    if request.method == 'POST':
        # Traitement du formulaire soumis
        # Récupération des données du formulaire
        nom = request.POST.get('nom')
        email = request.POST.get('email')
        salaire = request.POST.get('salaire')
        poste_id = request.POST.get('poste_id')

        # Validation basique (à améliorer avec les forms Django)
        if nom and email and salaire and poste_id:
            try:
                # Création du nouvel employé
                Employes.objects.create(
                    nom=nom,
                    email=email,
                    salaire=int(salaire),
                    poste_id_id=poste_id  # _id car c'est une ForeignKey
                )
                # Redirection vers la liste après création réussie
                return redirect('list_employees')
            except ValueError:
                # Gestion des erreurs de conversion (salaire non numérique)
                pass

    # Récupération de tous les postes pour le formulaire
    postes = Postes.objects.all()

    context = {
        'postes': postes,
    }

    return render(request, 'employes/ajouter_employe.html', context)


def edit_employee(request, employee_id):
    """
    Vue pour modifier un employé existant

    Args:
        employee_id (int): ID de l'employé à modifier
    """

    # Récupération de l'employé à modifier
    employe = get_object_or_404(Employes, id=employee_id)

    if request.method == 'POST':
        # Traitement du formulaire de modification
        nom = request.POST.get('nom')
        email = request.POST.get('email')
        salaire = request.POST.get('salaire')
        poste_id = request.POST.get('poste_id')

        # Validation et mise à jour
        if nom and email and salaire and poste_id:
            try:
                # Mise à jour des champs
                employe.nom = nom
                employe.email = email
                employe.salaire = int(salaire)
                employe.poste_id_id = poste_id

                # Sauvegarde en base de données
                employe.save()

                # Redirection vers la liste
                return redirect('list_employees')
            except ValueError:
                # Gestion des erreurs
                pass

    # Récupération des postes pour le formulaire
    postes = Postes.objects.all()

    context = {
        'employe': employe,  # Employé à modifier (pour pré-remplir le formulaire)
        'postes': postes,  # Liste des postes disponibles
    }

    return render(request, 'employes/modifier_employe.html', context)


def delete_employee(request, employee_id):
    """
    Vue pour supprimer un employé

    Args:
        employee_id (int): ID de l'employé à supprimer
    """

    # Récupération de l'employé à supprimer
    employe = get_object_or_404(Employes, id=employee_id)

    if request.method == 'POST':
        # Confirmation de suppression reçue
        employe.delete()  # Suppression de la base de données
        return redirect('list_employees')  # Redirection vers la liste

    # Affichage de la page de confirmation (GET)
    context = {
        'employe': employe,
    }

    return render(request, 'employes/supprimer_employe.html', context)


def list_postes(request):
    """
    Vue pour afficher la liste de tous les postes

    Utile pour la gestion des postes séparément
    """

    # Récupération de tous les postes
    postes = Postes.objects.all()

    # Compter le nombre d'employés par poste
    # Utilisation de l'annotation pour ajouter un champ calculé
    postes_avec_count = Postes.objects.annotate(
        nb_employes=Count('employee')  # Count des employés liés
    )

    context = {
        'postes': postes_avec_count,
    }

    return render(request, 'employes/liste_postes.html', context)