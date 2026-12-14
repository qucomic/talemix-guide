# Hôtes de secours (backupHosts)

N'utilisez qu'une image miroir du même site qui correspond à la syntaxe du chemin, de l'ID de travail, de l'ID du chapitre et de l'interface. Un site web séparé avec le même modèle mais des données différentes devrait toujours utiliser des règles différentes.

```json
{
  "host": "https://www.example.com",
  "backupHosts": ["https://mirror.example.net", "https://mirror.example.org"]
}
```

`backupHosts` peut être omis, jusqu'à 8. Remplissez une source complète HTTP (S), à l'exclusion des chemins, paramètres, clips, codes de compte; les noms de domaine répétés seront pesés et supprimés. HTTPS station principale n'autorise pas les noms de domaine de sauvegarde HTTP. La page d'édition peut être remplie avec un nom de domaine pour chaque ligne et un groupe est exporté.

## AutoSelection

- Lorsque la demande pour l'intérieur de la station de lancement est lancée pour la première fois, la station principale et le nom de domaine de sauvegarde sont émis avec une détection lumineuse et non supportée de GET . Utilisez le paragraphe de réponse seulement, sans soumettre une recherche, une connexion ou une autre forme d'activité, et sans enregistrer le cookie de détection. La première personne à revenir à la réponse normale est sélectionnée, et l'état d'erreur, la page d'espace de validation identifiée n'est pas une réponse normale.
- La même règle demande également de partager une adresse. La session en cours utilise un cache de diapositives de 10 minutes et continue de demander une extension; elle n'est pas répétée pour chaque image jusqu'à ce qu'elle soit inactive pendant longtemps, si le cache échoue, ou si elle est testée de sa propre initiative.
- Seulement connects/timeout/ TLS dysfonctionnements et 408, 502, 503, 504 peuvent déclencher une nouvelle sélection et un nouveau test pour le corps non demandé GET / HEAD . 401, 403, 404, 429, erreur de connexion/validation, et la résolution des blancs ne déclenchera pas un nouveau test.
- Public JSON / Formulaire POST Une requête peut également être soumise une fois dans le domaine sélectionné, mais elle ne sera pas automatiquement rejouée en raison d'un échec. Elle contient le numéro de compte, le mot de passe, les phrases token, un demandeur non transparent et d'autres effets secondaires. L'adresse originale est conservée par défaut et clairement autorisée à travers la source; elle est fixée manuellement et ne contourne pas la limite d'authentification. `auth` L'adresse de l'instruction est spécifiée.
- La première page de la détection n'est pas une validation de la page d'affaires : si la première page a échoué (par exemple, l'accès nécessite une connexion ou des codes d'authentification), l'adresse originale est conservée pour essayer la demande d'entreprise ; l'utilisateur peut également corriger manuellement le nom de domaine connu. La détection ne mesure que la réponse actuelle et ne garantit pas un taux d'absorption ultérieur ou la cohérence du contenu.

## Adresse et certificat

Seule la source de la liste de la station principale ou de la liste de sauvegarde doit être réécrite, le chemin réel, le code, les paramètres et les clips étant conservés; le lien relatif continue d'être analysé à partir de l'actuelle baseUrl et la couche de transfert est retirée à la source sélectionnée. Les tiers CDN , externe API ne réécrivent pas. Les images de la station et les ressources actuelles demeurent à la même adresse; les tiers directement consultés dans la page ou la ressource originale URL ne élargissent pas cette liste.

Switches avant l'injection de l'authentification. Cookie, Autoration, Host et l'en-tête d'authentification déclaré ne sont pas transmis depuis la source d'origine; l'en-tête d'authentification est réévalué en fonction de l'objectif réel `auth.inject.origins` et pathPrefix , et Cookie est conservé en fonction de la source respective. Le nom de domaine de sauvegarde n'entre pas automatiquement dans la plage de confiance d'authentification. Lorsqu'un état de connexion ou un paramètre sensible est en place, la sélection automatique exclut d'autres sources non autorisées et conserve la source d'origine; la requête sensible par défaut pour conserver l'adresse d'origine. Une sélection manuelle d'autres sources qui ne sont pas autorisées peut renvoyer à la station principale ou affiner la configuration d'authentification; un point d'entrée indépendant de cette source peut être requis.

## Sélection manuelle

Dans les menus "Plus d'informations" gérés par les règles, les règles avec un nom de domaine de sauvegarde apparaîtront sous le nom de "Sélection de fils d'information" . Prise en charge automatique, fixe ou de sauvegarde fixe nom de domaine affichera les lignes d'utilisation et les adresses actuelles, et peut être retesté en mode automatique. Fixé puis ne saute pas automatiquement. Les règles protégées continuent de masquer les noms de domaine et d'afficher uniquement les numéros de ligne fixe: ligne 1 (station principale), ligne 2 ... .

Les paramètres manuels sont enregistrés par les règles et la configuration du nom de domaine principal, et la règle JSON n'est pas réécrite. L'ancienne sélection fixe n'est pas suivie lorsque le nom de domaine principal est modifié.

## Politique par défaut pour les règles d'authentification

Les règles `auth` (y compris l'ancienne connexion compatible URL ) sont configurées pour utiliser la station principale par défaut, sans détecter ni changer automatiquement la ligne de sauvegarde. Les utilisateurs peuvent toujours définir la ligne manuellement dans la " sélection de ligne " ; le certificat d'authentification doit respecter la limite d'origine de la cible/ pathPrefix, et Cookie ne copie pas à travers le domaine. La règle d'authentification non configurée maintient la sélection automatique du mérite.

Configurer seulement lorsque l'utilisateur a confirmé le système d'authentification de partage de miroir `auth.allowHostSwitch: true` Et... `auth.inject[].origins` ou WebView Entrée de connexion. `origins` Il indique clairement les sources alternatives autorisées. Deux ne sont pas nécessaires. `allowHostSwitch` est une valeur booléenne optionnelle, false par défaut, ne prolonge pas la confiance des orgins; la requête d'authentification automatisée est toujours en attente pathPrefix Limite. Changez l'ancienne ligne cache et la sélection manuelle pour échouer et ré-appliquer la politique par défaut. Les requêtes de connexion originales utilisent toujours l'adresse de connexion explicitement configurée de l'auth.
