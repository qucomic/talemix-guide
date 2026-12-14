# Authentification des règles v1

Ce protocole est utilisé pour le compte du site, et non pour le système de compte iKan. Une seule session courante est enregistrée pour chaque règle; le mot de passe est par défaut et n'est chiffré qu'après que l'utilisateur l'a ouvert de sa propre initiative. Le nouveau certificat est écrit à la Plateforme de stockage sécurisé, la règle JSON n'enregistre que la méthode d'authentification.

## Emplacement de l'éditeur

Le mobile et l'extrémité du bureau peuvent modifier l'objet d'authentification complet dans "Edit rules login " , configuration du certificateur ( JSON ) " ; le bouton d'aide pour expliquer le champ de protocole. `auth` sera automatiquement introduit, enregistré avec l'édition ' JSON ' et laisser vide ou remplir `{}` pour supprimer la configuration. Illégal JSON , non objet, version non prise en charge du protocole et la mauvaise structure supérieure empêchera la règle originale d'être sauvegardée et préservée.

Seule la méthode d'authentification est remplie ici, sans le mot de passe ou le jeton réel; la preuve réelle est conservée indépendamment par le biais des règles d'accès.

## Connexion minimum API

En dessous de `auth` Objet peut être placé dans la règle normale iKan. Exemple utilise exemple.com, où l'adresse réelle doit être configurée en fonction du site cible.

```json
{
  "version": 1,
  "entries": [{
    "id": "password",
    "type": "api",
    "label": "账号登录",
    "fields": [
      {"name": "email", "label": "邮箱"},
      {"name": "password", "label": "密码", "secret": true}
    ],
    "request": {"url": "https://api.example.com/auth/sign-in", "method": "POST"},
    "success": {"path": "code", "equals": 200},
    "extract": [{"name": "accessToken", "source": "body", "path": "data.token", "required": true}]
  }],
  "inject": [{
    "header": "authorization",
    "template": "{{accessToken}}",
    "origins": ["https://api.example.com"],
    "pathPrefix": "/"
  }],
  "check": {
    "request": {"url": "https://api.example.com/users/profile"},
    "success": {"path": "code", "equals": 200}
  },
  "expired": {"status": 401}
}
```

`version` Current Only Support `1` , d'autres versions signalent clairement les erreurs. L'entrée est `api` -`manual` -`webview` ; plusieurs points d'accès sont sélectionnés par l'utilisateur. API Non requis pour le login `loginUrl` , `fields` C'est... `name` est le nom du champ de soumission. La requête de connexion fusionne le champ de table après le calcul de l'en-tête dynamique à JSON Encodage soumission; visible Content-Type conserve les valeurs originales et remplit avec le type par défaut seulement quand manquant (certains sites vérifient le cas de charset); `encoding: "form"` Modification UTF -8 Code de formulaire, conserve les cotes, `&` , chinois, etc. `request` Utiliser URL / objet de requête existant / `@js:` Syntaxe d'adresse, support `loadJs` et CryptoJS . Ne pas épeler une chaîne de mots de passe dans JS.

## Trempage et pré-requête

L'extrait est supporté par un certificat d'identification interne, `name` et la valeur par défaut pour `required` est `true` . `persist: false` indique qu'il est utilisé uniquement pour ce processus ; la valeur par défaut pour le retrait régulier de connexion est permanente et la pré-demande est ad hoc.

| `source` | Configurer | Source |
| --- | --- | --- |
| `body` | `path` | JSON répondeur à la demande d'authentification du client |
| `header` | `key` , facultatif `path` | En-tête de réponse d'authentification client, le nom n'est pas sensible à la casse; `path` en-tête d'analyse JSON |
| `cookie` | `key` | API Répond à Set-Cookie, ou contrôlé WebView à la source Cookie actuellement autorisée |
| `localStorage` | `key` , facultatif `path` | Contrôlé WebView Source actuelle autorisée |
| `sessionStorage` | `key` , facultatif `path` | Contrôlé WebView Source actuelle autorisée |
| `manual` | `name` Champs correspondants | Entrée du manuel d'interface native |

`path` Chemin du point de soutien (%1) `data.token` et JSONPath ( `$.data.token` . La valeur de stockage est JSON Première lecture de la chaîne `key` Encore. `path` Lit le champ interne. Vous devez être la preuve que vous êtes vide et que vous n'êtes pas autorisé à vous connecter.

Le niveau supérieur `prepare` est un maximum de cinq requêtes séquentielles: chacune contient `request` , optionnel `success` et `extract` . Le cookie pré-requis enregistre à la session de règle correspondante et la valeur provisoire extraite de CSRF peut être injectée dans la tête ou le corps de la demande suivante par `{{csrfToken}}` . La référence est remplacée par le client à la fin du script et n'est pas fournie en tant que variable globale JS . La demande d'authentification a toujours un délai.

`manual` Déclaration d'entrée `fields` et `extract` Par exemple, un `name: "accessToken"` . La boîte d'entrée de type mot de passe et l'entrée d'extrait avec le même nom. `webview` Déclaration d'entrée `url` Exact `origins` avec l'entrée d'extrait; clic utilisateur " Terminer Login " pour déclencher l'extraction. WebView Lire dans la source autorisée pour empêcher de sauter vers une source non déclarée. Différentes règles utilisent des sessions de navigateur temporaires isolées. iOS / macOS De Current Private WebView Impossible d'ouvrir le message HttpOnly ;Android/Windows ne lit actuellement que la page courante dans Cookie, non extrait HttpOnly . Le client ne retourne pas au dépôt global de cookies. Le navigateur externe du système et la page web tierce partie sont gratuits. XHR Le message texte, le scan et le code d'authentification du site Web peuvent être consultés par l'utilisateur sur le site Web. API Le défi multi-étapes est en dehors de la portée de la période actuelle.

## Inscription facultative et mot de passe du compte

Configurez l'option `registration` dans `auth` , séparée du login `entries` :

```json
"registration": {
  "url": "https://example.com/register",
  "origins": ["https://example.com"]
}
```

Lorsque configuré valide, la page de connexion affiche un < < numéro de compte d ' enregistrement > > ; elle est cachée lorsqu ' elle n ' est pas configurée. URL doit être une adresse absolue HTTPS à l ' intérieur de la source autorisée; `origins` contient des protocoles, des noms de domaine et des ports avec exactitude et ne peut être remplie dans aucun chemin. Une liste visible des sources est requise lorsque la vérification des sources croisées est nécessaire. Le client utilise une adresse temporaire indépendante WebView, limitant la navigation sur les pages, interdisant de nouvelles fenêtres et n ' injectant pas de documents de connexion existants; n ' intercepte pas ou n ' extrait pas de réponse réseau d ' enregistrement, ne lit pas le mot de passe d ' enregistrement, ne détermine pas automatiquement le succès, ne se connecte pas, ne se connecte pas automatiquement, et l ' utilisateur retourne à la connexion après avoir terminé. Cette configuration n 'inclut pas la source enregistrée dans la plage d ' injection Token.

API Le formulaire original fournit deux commutateurs client-fin sans ajouter de champs de règle : Se souvenir de l'ouverture par défaut du compte et de la fermeture par défaut du mot de passe. Seulement après que la connexion est réussie enregistre le champ coché ; le mot de passe est caché et ne sera pas automatiquement soumis automatiquement la prochaine fois seulement préremplis. Les modifications de commutateur peuvent immédiatement supprimer le champ sauvegardé et ne pas capturer l'entrée en attente. Les valeurs de champ sont utilisées indépendamment. `login-forms` Stockage sécurisé des espaces de nommage, sépare l'entrée de connexion de l'entrée de connexion et lie la cible de connexion ; n'apparaît pas dans les règles, les fichiers d'exportation, les scripts ou les journaux.

L'accord par défaut du mot de passe est toujours valide, et la seule nouvelle exception est l'initiative de l'utilisateur d'ouvrir le mot de passe mémorisé ; le fichier de page va changer avec le commutateur. L'aide de l'éditeur de règles d'authentification synchronise ces champs. Après avoir chargé le code mis à jour, re-entrer la page de connexion pour initialiser le nouveau formulaire.

## Utilisation et rafraîchissement des certificats

`inject` Pour chaque requête spécifiée, `header` , `template` , HTTPS `origins` et optionnel `pathPrefix` . La valeur originale est `{{accessToken}}` , Bearer utilise `Bearer {{accessToken}}` , Cookie peut utiliser `header: "cookie"` et modèle `sid={{sessionId}}; csrf={{csrfToken}}` . Plusieurs certificats peuvent être combinés dans un modèle . Seul le protocole, le nom de domaine, le port et la plage de chemin déclarés sont autorisés , et CDN doit être configuré indépendamment . Les configurations de règles / modifications de sources seront manquantes et nécessiteront une ré-entrée .

Le client injecte la preuve à envoyer. La tête dynamique refuse d'envoyer lorsque la tête d'authentification est la même que la tête d'authentification, empêchant ainsi la superposition silencieuse. Le contenu/authentification régulier HTTP n'est pas automatiquement redirigé (y compris les co-sources) lorsqu'il demande à porter la tête d'authentification, les règles doivent fournir une adresse finale HTTPS; le saut de source croisée non-authentifié supprime la tête de la requête originale. La recherche, la découverte, le répertoire, le texte du corps et l'image utilise le canal UACP; l'objet de l'image ne fera que déclarer la tête indépendante que l'image a vraiment besoin et ne copiera pas l'autorisation API.

`check` se compose de `request` , `success` ; il n'est sauvegardé que par des tests après extraction d'un certificat. Les conditions peuvent être spécifiées comme HTTP `status` ou comme un répondeur `path` + `equals` / `nonEmpty` . HTTP non-2x a toujours échoué. `expired` utilise le même format de condition et n'est considéré invalide que s'il est clairement apparié ; ne définissez pas toutes les erreurs 403 ou d'analyse comme ne pas se connecter.

Optionnel `refresh` Comprend également `request` -`success` -`extract` . La même règle est partagée avec une demande de réponse rafraîchissante et tardive avec des certificats mis à jour. Rejoue automatiquement jusqu'à un maximum, seulement une fois GET / HEAD ; POST Les effets secondaires de la connexion, de l'achat, etc. ne sont pas automatiquement réinitialisés. `retryRequest` , c'est une règle d'adresse de demande qui réévalue; `result` C'est la demande originale. `{url, method, headers, body}` , l'heure/nom/signature doit être recréé. L'appelant est invité à retourner lorsque l'entrée de résignation n'est pas fournie. Refresh ne retrace pas; l'erreur réseau ne supprime pas directement le document.

Authentification d'accès en ligne vidéo originale via CIRL: Le lecteur ne reçoit que des adresses aléatoires de capacité et ne reçoit pas de preuve de station. HEAD et l'information sur l'état par flux; HLS Listes maîtresses, sous-listes, fractions, ressources d'initialisation et clés URL sont réécrits à l'agent pour résoudre le chemin relatif avec l'adresse de la liste finale. Chaque ressource réelle et chaque redirection est re-soutenue selon une plage de sources claire; HTTPS Les downgrades sont refusés entre les sources. La chaîne n'écrit pas Token aux médias URL, télécharger des descriptions de CV ou des index de cache, et ferme l'agent lorsque le joueur détruit, commute la source ou ne parvient pas à initialiser. HLS List cap 2 MiB, chaque session de radiodiffusion a un maximum de 16384 ressources; il n'y a pas de support pour le protocole de lecteur supplémentaire DRM.

Téléchargement direct, HLS list/score/key download et lecture en ligne de lignes de tubes d'authentification de ressources communes de proxy. Les ressources de streaming sont basées uniquement sur un déclencheur clair HTTP , `expired.status` pour rafraîchir et ne pas lire le code d'affaires de jugement de texte binaire; la configuration de défaillance avec des conditions de texte ne déclenche pas rafraîchir dans ce canal. La même règle est partagée, GET / HEAD , qui est rafraîchi et rejoué au plus une fois, et Gamme; POST n'est pas rejoué automatiquement. Les signatures dynamiques sont toujours soumises à des règles qui fournissent la logique des requêtes qui peuvent être récupérées et ne peuvent pas être estampillées à la tête du média.

`logout` Configure les requêtes de sortie distante. Quitter supprime d'abord les certificats locaux, correspond aux cookies et aux sessions de page web, annule la connexion/ rafraîchissement et essaie de sortir à une extrémité distante; la défaillance suggère que les sessions distantes ne peuvent pas être révoquées. Supprimer les règles nettoie également les preuves.

## Anciennes règles et exportations

L'ancien `cookies` peut encore être importé et utilisé pour les anciennes règles, et les champs compatibles sont maintenus avec les codes de base de données. Le cookie de la nouvelle connexion web est enregistré dans une session de sécurité indépendante et plus est écrit dans les règles. Utilisez une marque de retrait visible après la sortie pour empêcher que l'ancien cookie préréglé ne soit automatiquement réactivé. Les règles orientées utilisateur exportent la suppression par défaut de l'ancien `cookies` , de sorte que le fichier partagé ne porte pas l'ancien login ; le code de base de données interne garde graphiquement les anciens champs pour éviter une perte silencieuse de l'état du compte original. Le nouveau Token, le cookie dynamique et le mot de passe que l'utilisateur choisit de retenir ne sont pas exportés des règles.

N'enregistrez pas la réponse originale à l'authentification, le corps de requête, le cookie, l'authentification ou la preuve manuelle dans le journal. L'authentification n'a pas indiqué l'utilisation des informations contrôlées et n'a pas montré le texte original de fin de service de l'écho mot de passe/Token possible.

### Déclare que la connexion est requise

`auth.requiredFor` est un tableau optionnel de chaînes de caractères. Par exemple, limitez la recherche à :

```json
{"version": 1, "requiredFor": ["search"]}
```

Appui `discover` (découverte), `search` (recherche), `detail` (détails), `chapter` (catalogue), `content` (texte du corps) et `all` (tous). Plusieurs opérations peuvent être combinées. L'omission ou les tableaux vides continuent avec un ancien comportement et ne seront pas activement interceptés. Les détails sont actuellement chargés par des requêtes de répertoire, de sorte que les requêtes de répertoire répondent à la fois aux requêtes de détail et de chapitre. `lock` n'ajoute pas VIP à la présentation.

Configurer simultanément `auth.entries` Ou vieux. `loginUrl` En tant que point d'entrée pour la connexion. L'ancienne connexion de page Web peut seulement être déclarée `auth.version`、`requiredFor` et facultatif `registration`, Cookie continue d'être enregistré indépendamment par le client. Le client suggère de mettre à jour les règles lorsque la connexion est demandée mais l'accès est manquant.

Le client vérifie les documents de connexion locaux avant la demande; « aller se connecter » est affiché lorsqu'il n'y a pas de preuve, et « se connecter » est affiché lorsqu'il y a un défaut clair. Lorsque la connexion est réussie, retourner à la page d'origine et essayer à nouveau, et annuler ne déclenche pas de réessayer. Les recherches multisources n'indiquent que la source touchée, et d'autres résultats continuent à apparaître. Ils ne seront pas génériques 403 ou plus VIP verrou pour supposer que la connexion est invalide; configuré `expired` La condition est toujours utilisée pour reconnaître la session comme invalide.


### Connexion Internet unifiée à auth

La nouvelle règle ne configure plus le niveau supérieur `loginUrl` . Le site de code d'authentification utilise la session Cookie complète :

```json
{
  "version": 1,
  "requiredFor": ["search"],
  "entries": [{
    "id": "web", "type": "webview", "label": "网页登录",
    "url": "https://example.com/login",
    "origins": ["https://example.com"],
    "cookieMode": "all"
  }]
}
```

`cookieMode: "all"` et `extract` Cross-crowding; ne pas remplir le cookie réel. HTTPS Les sauts de page Web peuvent être préservés; les sources croisées ou les rétrogrades ne sont pas autorisées à transporter des sessions de connexion. localStorage La méthode de retrait reste la même.

Ancien `loginUrl` automatiquement classé `auth.entries` à l'importation, à la lecture et à l'édition de la base de données; non vide `entries` a été donné la priorité, et la migration ne change pas sa configuration ou la plage de stockage Token. Cookie peut continuer à être utilisé directement sur la page de connexion dans l'ancien stockage sécurisé. L'ancienne règle presets Cookie 's première utilisation pour transférer le stockage sécurisé, et les données compatibles internes est conservé pour empêcher la migration d'être perdu; la priorité de sortie tag est donnée et n'entre jamais dans l'exportation publique. La page d'édition montre seulement auth, pas plus de connexion indépendante URL ou boîte d'entrée Cookie.


### Défaut public pour le formulaire de connexion API

`auth.entries[].fields[].defaultValue` est une chaîne optionnelle utilisée uniquement pour le préremplissage initial des formulaires de connexion pour API :

```json
{"id":"password","type":"api","fields":[
  {"name":"username","label":"账号","defaultValue":"public-account"},
  {"name":"password","label":"密码","secret":true,"defaultValue":"public-password"}
]}
```

Le mot de passe du compte par défaut est une information qui est partagée publiquement avec les règles et est utilisée uniquement pour les comptes partagés que l'auteur a l'intention de fournir; `secret` cache uniquement les cases d'entrée et ne chiffre pas le contenu des règles. Le client affiche "un compte partagé fourni par la source, modifié par lui-même" et l'utilisateur peut le modifier ou le vider, et doit cliquer sur le login. Il ne se connecte pas automatiquement, et il n'injecte pas la valeur par défaut dans le login web.

Les formulaires personnels ou les commutateurs de mémoire sauvegardés définissent la priorité : le mot de passe n'est vide que lorsque le numéro de compte est enregistré et le mot de passe partagé n'est pas mélangé ; ni réentrer ni remplir la valeur par défaut après la fermeture de la mémoire. Ni modifier, vider, ni modifier les paramètres de mémoire sur le déclencheur de la page courante ne rechargent. Les auteurs ajoutent ou modifient defaultValue ne invalident pas les formulaires personnels ou documents d'authentification existants.
