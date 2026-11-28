"""CyModelHub integration for this Tool’s model catalogue."""
from cytools_core.model_assets import ModelAssets, discovered, package

assets = ModelAssets()


import json
from pathlib import Path

PHONON_FILES = ('model.fermion', 'config.json', 'packed_manifest.json')


def phonon_contract(root, key, record=None):
    table = json.loads(Path(__file__).with_name('model-catalog.json').read_text('utf-8'))['profiles']
    key_map = {'phonon-2': 'five-value', 'phonon-2.5': 'five-value-25', 'phonon-2.5-en': 'five-value-25-en'}
    profile = table.get(key_map.get(key, ''), {})
    digests = (record or {}).get('sha256', {})
    return package(profile.get('name', key), [{'path': name, 'sha256': digests.get(name)} for name in PHONON_FILES],
                   repository=profile.get('repo', ''),
                   classification={'format': 'fermion', 'architecture': 'parakeet', 'modality': 'audio'})


def shared_phonon(root, key):
    return assets.shared_root(phonon_contract(root, key))


def diarization_contract(root):
    table = json.loads(Path(__file__).with_name('diarization-model-catalog.json').read_text('utf-8'))
    return package(table['model'], table['files'], repository=table['model'], revision=table['revision'])


def detect_local_models():
    import tool
    import diarization
    import nemotron
    import parakeet
    found = []
    paths = {parakeet.directory(tool.ROOT)}
    for key, item in tool.model_records().items():
        if not item.get('path'):
            continue
        if item.get('model', key) == parakeet.MODEL_ID:
            paths.add(Path(item['path']).resolve())
        elif record := discovered(item['path'], phonon_contract(tool.ROOT, key, item)):
            found.append(record)
    for path in sorted(paths):
        if record := discovered(path, parakeet.contract()):
            found.append(record)
    diar = diarization.model_record(tool.ROOT)
    if diar.get('path') and (record := discovered(diar['path'], diarization_contract(tool.ROOT))):
        found.append(record)
    nemo = nemotron.model_record(tool.ROOT)
    if nemo.get('path') and Path(nemo['path']).is_file():
        found.append({'path': str(Path(nemo['path']).resolve()), 'verify': 'hashes'})
    return found
