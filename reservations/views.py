from django.http import Http404, HttpResponse
from django.shortcuts import render

from .catalogue import MaterielIntrouvable, chercher, compter_par_categorie, filtrer


def etat(request):
    """Page de supervision : répond OK en texte brut."""
    return HttpResponse("OK", content_type="text/plain")


def catalogue(request):
    """Tout le catalogue, filtré par la recherche ?q= si elle est fournie."""
    q = request.GET.get("q", "")
    contexte = {
        "titre": "Catalogue",
        "materiels": filtrer(texte=q),
        "categories": compter_par_categorie(),
        "q": q,
    }
    return render(request, "reservations/catalogue.html", contexte)


def par_categorie(request, categorie):
    """Les matériels d'une catégorie ; 404 si la catégorie n'existe pas."""
    categories = compter_par_categorie()
    if categorie not in categories:
        raise Http404("Catégorie inconnue")
    contexte = {
        "titre": categorie.capitalize(),
        "materiels": filtrer(categorie=categorie),
        "categories": categories,
    }
    return render(request, "reservations/catalogue.html", contexte)


def fiche(request, reference):
    """La fiche d'un matériel ; 404 si la référence est inconnue."""
    try:
        materiel = chercher(reference)
    except MaterielIntrouvable:
        raise Http404("Matériel inconnu") from None
    return render(request, "reservations/materiel.html", {"materiel": materiel})
