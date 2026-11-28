---
id: troubleshooting
title: Résoudre un problème
description: Identifiez un échec d’installation ou de traitement et conservez les résultats utiles.
section: Guide
order: 70
parent: overview
previous: guide-lisez-moi
next:
sourceRevision: cce08ce23512eb42
---

## Parakeet est installé mais la transcription ne démarre pas {#first-check}

Vérifiez PyTorch CPU et les dépendances audio du modèle dans **Installation**. Avec Parakeet, la fenêtre et le chevauchement doivent tenir en 30 secondes. Réessayez sur un extrait court et consultez le journal si le traitement échoue.

## Un modèle ou un moteur est indisponible {#installation}

Vérifiez l’état d’installation du moteur sélectionné, pas seulement l’existence d’un dossier. Terminez les téléchargements manquants, contrôlez le format du modèle et ses besoins matériels. Pour un modèle restreint, obtenez l’accès sur le site officiel avant de réessayer.

## Un traitement échoue ou dure trop longtemps {#jobs}

Ouvrez le journal de l’application et lisez la dernière erreur. Sélectionnez et copiez les lignes utiles, ou copiez le journal complet pour signaler un problème. Vérifiez les sources, l’espace disque et la RAM/VRAM. Annulez un traitement depuis l’application et laissez son processus s’arrêter avant de modifier ou retirer ses fichiers.

## Conserver la sortie {#outputs}

Ouvrez ou exportez le résultat avant de terminer une tâche IA. Ses fichiers temporaires peuvent être nettoyés à sa fin. Conservez les sorties utiles dans une destination séparée ; le dossier privé d’un traitement n’est pas un stockage permanent de projet.
