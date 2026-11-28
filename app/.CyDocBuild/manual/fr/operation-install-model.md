---
id: operation-install-model
title: install_model
description: Télécharge ou réutilise un modèle vérifié sous CC BY 4.0. Pour Parakeet, l’opération installe aussi le composant audio privé si nécessaire.
section: Référence
order: 200
parent: operations
sourceRevision: 7c8b9aa94c30770b
---

Télécharge ou réutilise un modèle vérifié sous CC BY 4.0. Pour Parakeet, l’opération installe aussi le composant audio privé si nécessaire.

## Paramètres {#contract}

| Nom | Type | Obligatoire | Description |
|---|---|---|---|
| `model` | `string` | Non | Phonon-2 et Phonon-2.5-en sont des modèles anglophones. Phonon-2.5 et Parakeet v3 sont multilingues. `default="phonon-2"`, `enum=["phonon-2", "phonon-2.5", "phonon-2.5-en", "parakeet-tdt-0.6b-v3"]` |
| `license_accepted` | `boolean` | Non | Voir les paramètres de l’opération. `default=false` |
## Retours {#returns}

| Nom | Type | Obligatoire | Description |
|---|---|---|---|
| `path` | `string` | Oui | Voir les paramètres de l’opération.  |
| `sha256` | `object` | Oui | Voir les paramètres de l’opération.  |
| `format` | `value` | Oui | Voir les paramètres de l’opération.  |
| `verifiedBy` | `string` | Oui | Voir les paramètres de l’opération.  |
| `license` | `string` | Oui | Voir les paramètres de l’opération.  |

## Comportement et accès {#behaviour}

- Autorisations requises : `network`
- Moteurs : aucun déclaré.
- Annulation : prise en charge.

```powershell
runtime\python\Scripts\python.exe app\tool.py describe-operation install_model
```

[Installer le modèle officiel Parakeet](doc:installation#parakeet).

[Installer le modèle officiel Parakeet](doc:installation#parakeet).
