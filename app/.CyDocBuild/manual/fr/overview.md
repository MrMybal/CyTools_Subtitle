---
id: overview
title: CyTools_Subtitle
description: Transcrivez un fichier audio ou vidéo local en sous-titres minutés, examinez le média, modifiez le document et ajustez les retours à la ligne. Des moteurs de diarisation facultatifs ajoutent des locuteurs ; vérifiez leur disponibi
section: Guide
order: 0
previous:
next: installation#start
sourceRevision: c8e193cb617a96a9
---

Transcrivez un fichier audio ou vidéo local en sous-titres minutés, examinez le média, modifiez le document et ajustez les retours à la ligne. Des moteurs de diarisation facultatifs ajoutent des locuteurs ; vérifiez leur disponibilité avant utilisation.

## Premiers pas {#getting-started}

Suivez ce parcours avec un exemple court ou jetable avant de lancer un traitement important.

```steps
{"items": [{"title": "Ouvrir un extrait et choisir un modèle", "body": "Installez l’environnement de transcription et un modèle compatible. Sélectionnez le média source et les paramètres de transcription.", "result": "Le média est prêt à être prévisualisé et le moteur choisi apparaît dans les réglages de génération.", "troubleshooting": "Pour le modèle multilingue officiel, sélectionnez **NVIDIA Parakeet TDT 0.6B v3**. Suivez [les étapes d’installation](doc:installation#parakeet)."}, {"title": "Générer et relire les sous-titres", "body": "Lancez la transcription, puis contrôlez le minutage et le texte des sous-titres avec l’aperçu du média.", "result": "La liste des sous-titres affiche le texte et les temps à côté du média."}, {"title": "Conserver les fichiers utiles", "body": "Modifiez les sous-titres ou leur découpage, puis exportez le document. Si vous avez besoin de locuteurs, configurez séparément un moteur de diarisation et vérifiez ses étiquettes.", "result": "Vous disposez de sous-titres SRT ou VTT et d’un document JSON modifiable."}]}
```

```diagram
{"type": "flow", "title": "Premier parcours", "description": "Visualisez les étapes qui précèdent le premier résultat.", "nodes": [{"id": "step-1", "label": "Ouvrir un extrait et choisir un modèle", "x": 0, "y": 0}, {"id": "step-2", "label": "Générer et relire les sous-titres", "x": 285, "y": 0}, {"id": "step-3", "label": "Conserver les fichiers utiles", "x": 570, "y": 0}], "edges": [{"from": "step-1", "to": "step-2"}, {"from": "step-2", "to": "step-3"}]}
```

[Lire le guide d’utilisation](doc:guide-lisez-moi).

## Choisir une rubrique {#topics}

- [Installation et modèles](doc:installation)
- [Réglages et configurations enregistrées](doc:settings)
- [Résoudre un problème](doc:troubleshooting)
- [Automatisation et API](doc:operations)
