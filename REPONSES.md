# TP 1 · Réponses

Binôme : Hakim

## Question 1
Le projet config contient les réglages et la configuration de tout le site tandis que l'appli réservation contiennent les vues, les templates et le code métier

## Question 2
Django cherche les templates uniquement dans le dossier "template", s'en suivrais une erreur 500

## Question 3
L'exception permet l'obligation de traiter le cas introuvable

## Question 4
Dans def filtrer(*, texte="", categorie=""), l'étoile permet de rendre les peramètres suivants obligatoire

## Question 5
{% url %} permet à Django de calculer l'adresse à partir du nom de la route. Si un jour on change le chemin dans urls.py, tous les liens se mettent à jour tout seuls. Si on écrit l'adresse en dur il faut ensuite la corriger partout dans le code à la main et un oubli de changement donnerait un lien cassé 


## Question 6
On met dans le chemin ce qui identifie une ressource précise comme la référence d'un matériel, c'est une adresse stable, qu'on peut garder en favori
et si la ressource n'existe pas on renvoie une 404. On met dans la chaîne de requête ce qui est facultatif et qui change juste l'affichage, comme une recherche, un tri ou une page. C'est aussi là qu'un formulaire en GET envoie ses champs. Une recherche sans résultat affiche seulemenyt une liste vide

## Question 7
catalogue.py est du python qui ne dépend pas de Django. Si chercher levait une Http404, on ne pourrait plus l'utiliser en dehors du web, et on imposerait une réponse HTML. De plus l'API de la partie D doit répondre en JSON. C'est donc à la vue de décider comment transformer l'erreur en réponse HTTP

## Question 8
Pour /materiels/ord-0001/, c'est le routeur de Django qui décide. Si la référence ne respecte pas le format du convertisseur, alords aucune route ne correspond et la vue n'est même pas appelée. 
Pour /materiels/ZZZ-9999/, l'adresse est bien formée, donc la route correspond et la vue `fiche` est appelée. C'est elle qui renvoie l'erruer 404, quand chercher ne trouve pas le matériel.

## Question 9
/etat/ ne renvoie plus OK car c'est la vue de la route slug qui répond à la place. Django teste les routes dans l'ordre et prend la première qui correspond. Comme « etat » est un slug valide, la nouvelle route l'attrape avant la bonne. Il faut donc mettre les routes trop générales à la fin

## Question 10
L'API est utilisée par une application mobile qui attend du JSON. Si on lui renvoyait la page 404 en HTML, elle ne pourrait pas la lire ni afficher un message d'erreur correct. L'API doit toujours répondre dans le même format, avec le bon code 404 et un message en JSON, pour que l'application sache gérer l'erreur