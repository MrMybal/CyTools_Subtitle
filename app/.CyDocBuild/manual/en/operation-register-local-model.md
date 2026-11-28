---
id: operation-register-local-model
title: register_local_model
description: Verify a local Phonon-family folder or the pinned NVIDIA Parakeet files and reference them in place.
section: Reference
order: 200
parent: operations
revision: e9fd21216e2e413b
---

Verify a local Phonon-family folder or the pinned NVIDIA Parakeet files and reference them in place.

## Parameters {#contract}

| Name | Type | Required | Description |
|---|---|---|---|
| `path` | `string` | Yes | See the operation parameters.  |
| `name` | `string` | Yes | See the operation parameters.  |
| `model` | `string` | No | Phonon-2 and Phonon-2.5-en are English models. Phonon-2.5 and Parakeet v3 are multilingual. `default="phonon-2"`, `enum=["phonon-2", "phonon-2.5", "phonon-2.5-en", "parakeet-tdt-0.6b-v3"]` |
| `license` | `string` | No | See the operation parameters. `default="Not declared"` |
| `source` | `string` | No | See the operation parameters. `default=""` |
## Returns {#returns}

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | `string` | Yes | See the operation parameters.  |
| `path` | `string` | Yes | See the operation parameters.  |
| `sha256` | `object` | Yes | See the operation parameters.  |
| `format` | `value` | Yes | See the operation parameters.  |
| `name` | `string` | Yes | See the operation parameters.  |
| `model` | `string` | Yes | See the operation parameters.  |
| `license` | `string` | Yes | See the operation parameters.  |
| `source` | `string` | Yes | See the operation parameters.  |

## Behaviour and access {#behaviour}

- Required permissions: none declared.
- Backends: none declared.
- Cancellation: supported.

```powershell
runtime\python\Scripts\python.exe app\tool.py describe-operation register_local_model
```

[Install the official Parakeet model](doc:installation#parakeet).
