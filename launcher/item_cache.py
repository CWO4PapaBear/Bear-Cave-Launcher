"""Revision-based item tooltip recovery. Never touches player settings or assets."""
import hashlib
import json
import re
import shutil
import uuid
from pathlib import Path
from urllib.request import Request

from . import updater
from .cache_repair import safe_path
from .transport import urlopen

FILES = ('itemcache.wdb', 'itemnamecache.wdb', 'itemstatcache.wdb')
REALMS = ('Area 52 - Free-Pick', 'Area 52 - Local GM Pilot', 'Area-52')
URL = 'https://raw.githubusercontent.com/CWO4PapaBear/Area52-FreePick-Client/main/channels/area52.json'


def valid_revision(value):
    if type(value) is not int or not 1 <= value <= 2147483647:
        raise ValueError('Invalid item-data revision')
    return value


def remote_revision():
    request = Request(URL, headers={'Cache-Control': 'no-cache', 'User-Agent': 'BearCaveLauncher'})
    with urlopen(request, timeout=4, allow_redirects=False) as response:
        raw = response.read(16385)
    if len(raw) > 16384:
        raise ValueError('Oversized item revision response')
    value = json.loads(raw).get('item_cache_revision')
    return None if value is None else valid_revision(value)


def revision(resources, state, environment):
    if environment not in ('development', 'cloud'):
        raise ValueError('Unknown server environment')
    config = Path(resources)/'config/item-cache.json'
    defaults = json.loads(config.read_text()) if config.exists() else {'cloud': 1, 'development': 1}
    value = valid_revision(defaults[environment])
    if environment == 'development':
        return value
    saved = state/'item-cache-cloud-revision.json'
    safe_path(state, saved)
    safe_path(state, saved.with_name(saved.name+'.new'))
    if saved.exists():
        value = max(value, valid_revision(json.loads(saved.read_text())['revision']))
    try:
        remote = remote_revision()
    except (OSError, ValueError, TypeError, AttributeError):
        remote = None  # Offline is not evidence of a new revision.
    if remote is not None and remote > value:
        updater.save_json(saved, {'revision': remote})
        value = remote
    return value


def targets(root):
    base = root/'Cache/WDB'
    safe_path(root, base)
    if not base.exists():
        return []
    result = []
    for locale in sorted(base.iterdir()):
        if not re.fullmatch(r'[a-z]{2}[A-Z]{2}', locale.name):
            continue
        safe_path(root, locale)
        if not locale.is_dir():
            continue
        for folder in (locale, *(locale/name for name in REALMS)):
            for name in FILES:
                path = folder/name
                safe_path(root, path)
                if path.exists():
                    if not path.is_file():
                        raise ValueError('Invalid item cache path')
                    result.append(path)
    return result


def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def refresh(root, state, environment, revision, manual=False, guard=None):
    guard = guard or updater.ensure_closed
    guard()
    valid_revision(revision)
    if environment not in ('development', 'cloud'):
        raise ValueError('Unknown server environment')
    stamp = state/'item-cache.json'
    safe_path(state, stamp)
    safe_path(state, stamp.with_name(stamp.name+'.new'))
    desired = {'schema': 1, 'environment': environment, 'revision': revision}
    if not manual and stamp.exists() and json.loads(stamp.read_text()) == desired:
        return 0
    files = targets(root)
    backup = state/'item-cache-backups'/uuid.uuid4().hex
    safe_path(state, backup)
    backup.mkdir(parents=True)
    records = []
    removed = []
    try:
        for path in files:
            safe_path(root, path)
            before = digest(path)
            copy = backup/path.relative_to(root)
            copy.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, copy)
            if digest(copy) != before or digest(path) != before:
                raise RuntimeError('Item cache changed while backing up; retry with game closed')
            records.append((path, copy, before))
        updater.save_json(backup/'receipt.json', dict(desired, files=[{'path':str(p.relative_to(root)), 'sha256':h} for p,_,h in records]))
        for path, copy, before in records:
            guard()
            safe_path(root, path)
            if digest(path) != before:
                raise RuntimeError('Item cache changed before refresh; backup retained')
            path.unlink()
            removed.append((path, copy))
        guard()
        updater.save_json(stamp, desired)
    except BaseException:
        for path, copy in reversed(removed):
            safe_path(root, path)
            if path.exists():
                raise RuntimeError('Cache changed during recovery; original backups retained')
            shutil.copy2(copy, path)
            if digest(path) != digest(copy):
                raise RuntimeError('Cache restore failed; original backups retained')
        raise
    return len(files)


def prepare(root, state, resources, environment, manual=False):
    if manual:
        # Manual recovery must work without network access.
        config = Path(resources)/'config/item-cache.json'
        values = json.loads(config.read_text()) if config.exists() else {'cloud':1, 'development':1}
        value = valid_revision(values[environment])
        saved = state/'item-cache-cloud-revision.json'
        safe_path(state, saved)
        if environment == 'cloud' and saved.exists():
            value = max(value, valid_revision(json.loads(saved.read_text())['revision']))
    else:
        value = revision(resources, state, environment)
    return refresh(root, state, environment, value, manual=manual)
