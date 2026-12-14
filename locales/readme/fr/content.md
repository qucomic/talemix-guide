### Exigences relatives aux durées d'exécution

- Android 7.0 ou plus tard ( API 24). L'installation d'un APK à l'extérieur d'un magasin peut nécessiter la permission d'installation à l'application qui ouvre le fichier.
- iOS 13.0 ou plus tard est la cible de déploiement configurée. Utilisez le lien de distribution listé pour la version quand une est disponible.

## Caractéristiques du projet

- Lisez des romans et des mangas, regardez des vidéos et des courts métrages, et écoutez de la musique ou des livres audio.
- Découvrez et recherchez le contenu par des règles. Les règles peuvent analyser les détails, les listes de chapitres et le contenu.
- Configurez les sélecteurs, les requêtes, la pagination et le traitement JavaScript en JSON .
- Importer un fichier ou s'abonner à une collection de règles. Les auteurs de règles peuvent conserver leurs collections indépendamment.
- Utilisez les favoris, l'historique, les téléchargements hors ligne où pris en charge, et 16 langages d'interface.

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

## Développement des règles

Commencez par le manuel complet et son index de chapitre. Les sujets incluent les champs, les requêtes, les sélecteurs, JavaScript , la pagination, les images, l'authentification, les serveurs de sauvegarde et les recommandations de court-drama. Utilisez les échantillons téléchargeables pour apprendre le format d'importation.

## Règles d'écriture avec un agent d'IA

Un agent peut lire la compétence d'écriture des règles du dépôt pour rédiger et vérifier les règles JSON. Si l'agent ne découvre pas automatiquement les compétences, demandez-lui de lire explicitement le fichier de compétences.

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
