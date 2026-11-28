---
id: operation-register-local-model
title: register_local_model
description: Vérifie un dossier de la famille Phonon ou les fichiers NVIDIA Parakeet épinglés et les référence à leur emplacement.
section: Référence
order: 200
parent: operations
sourceRevision: e9fd21216e2e413b
---

Vérifie un dossier de la famille Phonon ou les fichiers NVIDIA Parakeet épinglés et les référence à leur emplacement.

## Paramètres {#contract}

| Nom | Type | Obligatoire | Description |
|---|---|---|---|
| `path` | `string` | Oui | Voir les paramètres de l’opération.  |
| `name` | `string` | Oui | Voir les paramètres de l’opération.  |
| `model` | `string` | Non | Phonon-2 et Phonon-2.5-en sont des modèles anglophones. Phonon-2.5 et Parakeet v3 sont multilingues. `default="phonon-2"`, `enum=["phonon-2", "phonon-2.5", "phonon-2.5-en", "parakeet-tdt-0.6b-v3"]` |
| `license` | `string` | Non | Voir les paramètres de l’opération. `default="Not declared"` |
| `source` | `string` | Non | Voir les paramètres de l’opération. `default=""` |
## Retours {#returns}

| Nom | Type | Obligatoire | Description |
|---|---|---|---|
| `id` | `string` | Oui | Voir les paramètres de l’opération.  |
| `path` | `string` | Oui | Voir les paramètres de l’opération.  |
| `sha256` | `object` | Oui | Voir les paramètres de l’opération.  |
| `format` | `value` | Oui | Voir les paramètres de l’opération.  |
| `name` | `string` | Oui | Voir les paramètres de l’opération.  |
| `model` | `string` | Oui | Voir les paramètres de l’opération.  |
| `license` | `string` | Oui | Voir les paramètres de l’opération.  |
| `source` | `string` | Oui | Voir les paramètres de l’opération.  |

## Comportement et accès {#behaviour}

- Autorisations requises : aucune déclarée.
- Moteurs : aucun déclaré.
- Annulation : prise en charge.

```powershell
runtime\python\Scripts\python.exe app\tool.py describe-operation register_local_model
```

[Installer le modèle officiel Parakeet](doc:installation#parakeet).
