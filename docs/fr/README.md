# TaleMix

Lire des romans et des manga. Regarder des vidéos. Écouter l'audio. TaleMix rassemble ces expériences dans une application avec des sources que vous pouvez ajouter à travers des règles.

[Guide des règles](../fr/rules/README.md) · [Exemples de règles](../../rule_example/all.json)

**Langue** · [English](../en/README.md) · [简体中文](../zh/README.md) · [繁體中文](../zh-Hant/README.md) · [日本語](../ja/README.md) · [한국어](../ko/README.md) · [Español (Latinoamérica)](../es-419/README.md) · [Português (Brasil)](../pt-BR/README.md) · [Bahasa Indonesia](../id/README.md) · [हिन्दी](../hi-IN/README.md) · [Tiếng Việt](../vi/README.md) · [ไทย](../th/README.md) · [Français](../fr/README.md) · [Русский](../ru/README.md) · [Filipino](../fil/README.md) · [Bahasa Melayu](../ms/README.md) · [العربية](../ar/README.md)

## Téléchargement et installation

Choisissez une version disponible pour votre appareil. Importez une règle ou un abonnement pour ajouter des sources de contenu.

- **Android** — Lien de téléchargement à venir
- **iOS** — Lien de téléchargement à venir

### Exigences relatives aux durées d'exécution

- Android 7.0 ou plus tard ( API 24). L'installation d'un APK à l'extérieur d'un magasin peut nécessiter la permission d'installation à l'application qui ouvre le fichier.
- iOS 13.0 ou plus tard est la cible de déploiement configurée. Utilisez le lien de distribution listé pour la version quand une est disponible.

## Captures d’écran

| Accueil | Recherche | Séries courtes |
|:---:|:---:|:---:|
| <img src="../../screenshots/home.png" width="200" alt="Accueil"> | <img src="../../screenshots/search.png" width="200" alt="Recherche"> | <img src="../../screenshots/shorts.png" width="200" alt="Séries courtes"> |

| Historique | Catégories | Lecteur de romans |
|:---:|:---:|:---:|
| <img src="../../screenshots/history.png" width="200" alt="Historique"> | <img src="../../screenshots/classify.png" width="200" alt="Catégories"> | <img src="../../screenshots/read.png" width="200" alt="Lecteur de romans"> |

| Lecteur de mangas | Lecteur vidéo | Mes téléchargements |
|:---:|:---:|:---:|
| <img src="../../screenshots/comic_read.png" width="200" alt="Lecteur de mangas"> | <img src="../../screenshots/play.png" width="200" alt="Lecteur vidéo"> | <img src="../../screenshots/download.png" width="200" alt="Mes téléchargements"> |

## Caractéristiques du projet

- Lisez des romans et des mangas, regardez des vidéos et des courts métrages, et écoutez de la musique ou des livres audio.
- Découvrez et recherchez le contenu par des règles. Les règles peuvent analyser les détails, les listes de chapitres et le contenu.
- Configurez les sélecteurs, les requêtes, la pagination et le traitement JavaScript en JSON .
- Importer un fichier ou s'abonner à une collection de règles. Les auteurs de règles peuvent conserver leurs collections indépendamment.
- Utilisez les favoris, l'historique, les téléchargements hors ligne où pris en charge, et 16 langages d'interface.

## Premiers pas

Ouvrez Découvrir pour parcourir les sources activées, ou utilisez Recherche pour trouver un titre. Ouvrez Paramètres pour modifier le langage de l'interface ou gérer les règles et abonnements.

## Publication indépendante pour les auteurs de règles

Les auteurs de règles peuvent maintenir leurs propres sources, catégories, comportement de recherche, noms, icônes, abonnements et promotions optionnelles. Partagez un abonnement URL directement ou sous forme de code QR. TaleMix exécute les règles et affiche les résultats.

### Publication du flux de travail

1. Ecrivez et testez vos règles. Publiez leur JSON à une adresse accessible au public HTTPS.
2. Pour ajouter une promotion d'auteur, définissez `adUrl` à un article distinct HTTPS URL qui renvoie l'objet de l'annonce JSON.
3. Dans TaleMix , ajouter l'abonnement URL pour importer ses règles.
4. Après avoir modifié les règles, rafraîchir l'abonnement en TaleMix pour récupérer la nouvelle configuration.
5. Maintenez les données publicitaires indépendamment. Le client prend des modifications lorsqu'il récupère les données publicitaires à nouveau.

> L'abonnement et la publicité URLs sont séparés. Utilisez un paramètre JSON pour `adUrl` , plutôt que l'image URL elle-même.

### Champs d'annonce d'auteur

| Champ | Désignation des marchandises |
| --- | --- |
| `version` | Nombre entier requis, actuellement `1` . |
| `ads` | Tableau obligatoire. Un tableau vide signifie qu'il n'y a pas d'annonces d'auteur. |
| `id` | Identifiant non vide requis, unique dans la réponse. |
| `placement` | Utilisation `category_masonry` , `detail_card` , `reader_chapter_end` , ou `video_preroll` . |
| `imageUrl` / `targetUrl` | Les annonces d'images utilisent absolu HTTPS URLs . |
| `videoUrl` | Requis pour la pré-roll. Utilisez un lien HTTPS MP4. Les clips jouent pendant au plus 15 secondes, peuvent être ignorés après 5 secondes, et le temps est écoulé après 10 secondes si la lecture n'a pas commencé. |
| `posterUrl` | Image absolue en option HTTPS affichée pendant que le pré-rouleau se charge. |
| `title` | Requis pour les annonces détaillées et en fin de chapitre, facultatif pour pré-roulement, inutilisé dans la catégorie tuiles. |
| `description` / `buttonText` | Texte facultatif pour les annonces détaillées et en fin de chapitre. |
| `openMode` | Facultatif. `in_app` ouvre en TaleMix , tandis que `external` se retire au système. Par défaut à `in_app` . |

Les ratios d'image recommandés sont 5:7 pour les catégories et 1:1 pour les détails et les annonces en fin de chapitre. Différents ratios sont encroisés au centre. Chaque placement lit jusqu'à cinq entrées valides. La publicité JSON incluse utilise l'exemple URLs pour démontrer le format.

## Exemples de règles

Téléchargez le bundle ou un fichier JSON individuel et importez-le à partir de la gestion des règles. Ces exemples utilisent le contenu démo original avec un résultat de recherche fixe, de sorte que vous pouvez inspecter le flux complet sans compte.

[Les quatre exemples](../../rule_example/all.json) · [Romans](../../rule_example/novel.json) · [Mangas](../../rule_example/manga.json) · [Vidéos](../../rule_example/video.json) · [Audio](../../rule_example/audio.json) · [Champs d'annonce d'auteur JSON](../../rule_example/rule_ads.json)

Lors de l'hébergement de ce site, définissez l'URL de base publique au moment de la construction pour générer des fichiers d'importation qui pointent vers vos installations hébergées.

## Développement des règles

Commencez par le manuel complet et son index de chapitre. Les sujets incluent les champs, les requêtes, les sélecteurs, JavaScript , la pagination, les images, l'authentification, les serveurs de sauvegarde et les recommandations de court-drama. Utilisez les échantillons téléchargeables pour apprendre le format d'importation.

[Guide des règles](../fr/rules/README.md)

- [Référence des champs](../fr/rules/01-fields.md)
- [Adresses et requêtes](../fr/rules/02-address-and-request.md)
- [Sélecteurs et valeurs](../fr/rules/03-selectors-and-values.md)
- [JavaScript](../fr/rules/04-javascript.md)
- [Pagination et sessions](../fr/rules/05-pagination-and-session.md)
- [Images et transformations](../fr/rules/06-images-and-transforms.md)
- [Exemples complets](../fr/rules/07-examples.md)
- [Dépannage](../fr/rules/08-troubleshooting.md)
- [Authentification des règles v1](../fr/rules/09-authentication.md)
- [Hôtes de secours (backupHosts)](../fr/rules/10-backup-hosts.md)
- [Recommandations de séries courtes](../fr/rules/11-short-drama-recommendations.md)

## Règles d'écriture avec un agent d'IA

Un agent peut lire la compétence d'écriture des règles du dépôt pour rédiger et vérifier les règles JSON. Si l'agent ne découvre pas automatiquement les compétences, demandez-lui de lire explicitement le fichier de compétences.

- [writing-talemix-rules](../../.agents/skills/writing-talemix-rules/SKILL.md)
- [validate_rule.py](../../.agents/skills/writing-talemix-rules/scripts/validate_rule.py)

### Exemple d'invite

```text
Read .agents/skills/writing-talemix-rules/SKILL.md first.
Create a manga rule for a site I am authorized to use.
Support search, categories, chapters, images, and pagination.
```

Exécuter le validateur sur un objet ordinaire JSON règle, puis vérifier les résultats réels à l'intérieur TaleMix .

```sh
python3 .agents/skills/writing-talemix-rules/scripts/validate_rule.py path/to/rule.json
```

## Déclaration d'utilisation

TaleMix exécute les règles et affiche le contenu récupéré de leurs sources. Les règles de démo et les annonces d'auteurs illustrent le format. Les auteurs de règles sont responsables des sources, des promotions et des configurations qu'ils publient.

## Commentaires

Lorsque vous signalez un problème, incluez la version de l'application, la plate-forme, le modèle de périphérique et les étapes pour le reproduire.

## A propos de ce dépôt

Ce dépôt contient TaleMix liens de publication, captures d'écran, documentation des règles, et des exemples. Le code d'application est maintenu séparément.
