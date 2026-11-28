---
id: overview
title: CyTools_Subtitle
description: Transcribe local audio or video into timed subtitles, inspect media, edit the document and adjust line breaks. Optional diarization backends add speaker labels; inspect their availability before use.
section: Guide
order: 0
previous:
next: installation#start
revision: c8e193cb617a96a9
---

Transcribe local audio or video into timed subtitles, inspect media, edit the document and adjust line breaks. Optional diarization backends add speaker labels; inspect their availability before use.

## Getting started {#getting-started}

Work through this sequence with a short or disposable example before running a large job.

```steps
{"items": [{"title": "Open a clip and select a model", "body": "Install the transcription runtime and a compatible model. Select the source media and transcription settings.", "result": "The media is ready to preview and the chosen engine is available in the generation settings.", "troubleshooting": "For the official multilingual model, select **NVIDIA Parakeet TDT 0.6B v3**. See [the installation steps](doc:installation#parakeet)."}, {"title": "Generate and review captions", "body": "Run transcription, then inspect subtitle timing and text against the media preview.", "result": "The cue list shows text and times alongside your media."}, {"title": "Keep the files you need", "body": "Edit or reflow the subtitles and export the document. If speakers are needed, configure a diarization backend separately and review its labels.", "result": "Your output includes subtitle text in SRT or VTT and an editable JSON document."}]}
```

```diagram
{"type": "flow", "title": "First workflow", "description": "See what comes before the first result.", "nodes": [{"id": "step-1", "label": "Open a clip and select a model", "x": 0, "y": 0}, {"id": "step-2", "label": "Generate and review captions", "x": 285, "y": 0}, {"id": "step-3", "label": "Keep the files you need", "x": 570, "y": 0}], "edges": [{"from": "step-1", "to": "step-2"}, {"from": "step-2", "to": "step-3"}]}
```

[Read the user guide](doc:guide-lisez-moi).

## Choose a topic {#topics}

- [Installation and models](doc:installation)
- [Settings and saved configurations](doc:settings)
- [Troubleshooting](doc:troubleshooting)
- [Automation and API](doc:operations)
