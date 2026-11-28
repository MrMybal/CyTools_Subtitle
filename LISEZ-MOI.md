# CyTools_Subtitle

[Documentation (locale)](app/Documentation/Documentation.html#/fr/overview) · [Site web (version locale)](website/README.md#build-and-preview)

Archive Windows portable : extrayez tout le ZIP dans un dossier accessible en écriture, puis lancez **CyTools_Subtitle.exe**. Python et les bibliothèques du lecteur et de l’interface sont inclus. Dans Installation, consultez la licence de PyTorch et cliquez **Download / repair PyTorch**, puis téléchargez les modèles dans l’onglet Installation après consultation de leur licence. Pour une installation depuis les sources, exécutez d’abord app/install.ps1.

1. Ouvrez votre fichier dans **Media & generation** ou déposez-le dans la fenêtre. Pour un WAV seul, la prévisualisation montre la forme d’onde et la réplique en cours. Cliquez sur la forme d’onde pour déplacer la lecture.
2. Choisissez **phonon-2** pour l’anglais ou **phonon-2.5** pour le français et le multilingue.
3. Cliquez **Generate subtitles**. Les fenêtres audio sont traitées une par une.
4. Contrôlez avec lecture/pause et la timeline. **Subtitle editor** permet de modifier textes, débuts/fins et descriptions sonores.
5. Choisissez un dossier d’export puis **Export SRT / VTT / JSON**.

**Options** : français/anglais, thème, taille du texte, licences, configurations JSON et autosave facultative. Charger une configuration ne lance aucun traitement.

**Installation** : télécharger, reprendre, réparer et référencer des modèles locaux compatibles. Le filtre vocal réduit le bruit ; il ne sépare pas les voix de la musique. Les descriptions de sons sont ajoutées par l’utilisateur ou l’IA après écoute.

**IA/MCP** : consultez [app/README.md](app/README.md) et app/mcp-config.example.json. Les chemins absolus sont acceptés sans copie manuelle. Exportez les résultats souhaités avant la fin d’une tâche IA temporaire.

Windows x64 et calcul CPU testés. Linux/macOS non validés. Le paquet Windows portable inclut son propre Python 3.11.9. L’installation depuis les sources requiert Python 3.11 et app/install.ps1 ou app/install.sh.

Le dépôt GitHub se configure dans **Updates** ; aucun dépôt public présumé. Les mises à jour app/ s’activent au redémarrage avec restauration, en préservant data/ et runtime/.

Preuves : data/reports/. Sources, licences et guides : app/.


Version 0.2.0 : la correction des durées et chevauchements est automatique pour les nouvelles générations. Dans Subtitle editor, le bouton **Repair reading time and overlaps** corrige aussi un ancien résultat sans relancer Phonon. Les limites se règlent dans Segmentation & layout ; les cas trop rapides restent signalés pour préserver la synchronisation et le texte complet.

Version 0.2.1 : l’application est sous GNU Affero General Public License version 3 uniquement (AGPL-3.0-only), copyright (c) 2026 Cyberalien. Voir LICENSE. Le SDK CyToolsCore reste MIT ; les bibliothèques et modèles conservent leurs licences respectives.

Version 0.2.2 : paquet Windows portable avec runtime privé inclus. Les modèles se téléchargent séparément. Les releases privées se téléchargent dans le navigateur avec un compte autorisé ; l’updater intégré nécessite actuellement une release publique.

Version 0.3.0 : PyTorch, SymPy, NetworkX et mpmath ne sont plus inclus dans le ZIP de base. Installation propose leur téléchargement privé, leur vérification et leur réparation. Le lecteur et l’éditeur fonctionnent sans PyTorch. Pour migrer depuis 0.2.x, extrayez le nouveau paquet dans un dossier séparé et référencez les modèles existants sans les déplacer.

Version 0.4.0 : interface CyUI avec navigation latérale, lecteur synchronisé, recherche dans les répliques et édition des timings. Cinq thèmes, deux densités et taille du texte dans Options. Anglais par défaut, français sélectionnable. PyTorch et modèles restent téléchargés séparément.

Version 0.4.1 : correction du crash de prévisualisation avec certaines largeurs de capture. Déposez un fichier audio/vidéo ou un document JSON de sous-titres depuis l’Explorateur dans la fenêtre pour l’ouvrir.

Version 0.5.0 : identification facultative des locuteurs avec Community-1, noms modifiables, attribution par réplique et exports avec noms. Installez séparément le moteur CPU et les poids dans Installation après acceptation des conditions Hugging Face. Aucun jeton dans les configurations ou paramètres MCP.

0.5.1 : correction des sous-titres réduits à de la ponctuation et des coupures parasites en bord de mot. Les mots et les détections brutes du modèle sont conservés ; les erreurs de transcription et de locuteur doivent toujours être relues.

Version 0.6.0 : moteur facultatif NVIDIA Nemotron 3 pour attribuer les voix, sur CPU ou CUDA. Dans Installation, consultez puis acceptez explicitement les licences OpenMDW 1.1 (modèle) et Apache 2.0 (runtime), et téléchargez le runtime choisi ainsi que le modèle Q8_0. En génération ou dans Speakers, choisissez NVIDIA et CPU/CUDA. Phonon continue de produire le texte et ses timings ; le GPU NVIDIA concerne ici l’attribution des voix. Le modèle (~107 Mo) et le runtime (~6 Mo CPU / ~102 Mo CUDA) sont téléchargés séparément. Certains passages peuvent rester sans locuteur et doivent être relus. Voir [le guide NVIDIA](app/Docs/NvidiaDiarization.md).

Version 0.7.0 : migration vers les modules partagés CyUI 1.2. Timeline des répliques avec déplacement/découpe et annulation par Échap, inspecteur commun, historique Ctrl+Z/Ctrl+Y, palette Ctrl+Maj+P, lecteur Images, journaux Diagnostics et édition JSON commune. Les modèles, traitements et formats restent conservés. Voir [le guide de migration](app/Docs/CyUIMigration.md).


## Documentation locale

Dans l’application, ouvrir **Options → Ouvrir le manuel local (F1)** ou appuyer sur **F1**. Le lecteur hors ligne complet est livré dans `app/Documentation/Documentation.html`. [Régénérer le manuel](app/.CyDocBuild/README.md).

## Modèles partagés avec CyModelHub

Installez [CyModelHub](https://github.com/MrMybal/CyModelHub) séparément pour partager
les modèles sur cet ordinateur. Au démarrage, l’application enregistre les modèles
persistants qu’elle détecte. Un modèle compatible et vérifié peut être utilisé à son
emplacement actuel. Ouvrez **Options → Modèles partagés** pour consulter la dernière
synchronisation, voir les erreurs ou actualiser le catalogue. Les modèles existants
restent utilisables si le Hub est indisponible.

Dans la CLI ou via MCP, utilisez `model_hub_sync_status` pour consulter le résultat,
`model_hub_sync` pour actualiser et `model_hub_check` pour vérifier la disponibilité
et l’intégrité d’un modèle.

[Moteurs locaux et distants CyEIP](app/Docs/EnginePeer.fr.md).
