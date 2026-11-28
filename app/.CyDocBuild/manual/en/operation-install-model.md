---
id: operation-install-model
title: install_model
description: Download or reuse a verified CC BY 4.0 model. For Parakeet, this also installs the private audio component if needed.
section: Reference
order: 200
parent: operations
revision: 7c8b9aa94c30770b
---

Download or reuse a verified CC BY 4.0 model. For Parakeet, this also installs the private audio component if needed.

## Parameters {#contract}

| Name | Type | Required | Description |
|---|---|---|---|
| `model` | `string` | No | Phonon-2 and Phonon-2.5-en are English models. Phonon-2.5 and Parakeet v3 are multilingual. `default="phonon-2"`, `enum=["phonon-2", "phonon-2.5", "phonon-2.5-en", "parakeet-tdt-0.6b-v3"]` |
| `license_accepted` | `boolean` | No | See the operation parameters. `default=false` |
## Returns {#returns}

| Name | Type | Required | Description |
|---|---|---|---|
| `path` | `string` | Yes | See the operation parameters.  |
| `sha256` | `object` | Yes | See the operation parameters.  |
| `format` | `value` | Yes | See the operation parameters.  |
| `verifiedBy` | `string` | Yes | See the operation parameters.  |
| `license` | `string` | Yes | See the operation parameters.  |

## Behaviour and access {#behaviour}

- Required permissions: `network`
- Backends: none declared.
- Cancellation: supported.

```powershell
runtime\python\Scripts\python.exe app\tool.py describe-operation install_model
```

[Install the official Parakeet model](doc:installation#parakeet).

[Install the official Parakeet model](doc:installation#parakeet).
