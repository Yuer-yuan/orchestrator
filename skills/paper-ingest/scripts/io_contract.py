"""Shared file/JSON contracts. No browser or conversion side effects."""
import contextlib
import json
from pathlib import Path
import shutil
import sys
import tempfile


def write_json(path, value):
    Path(path).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def emit(value):
    print(json.dumps(value, ensure_ascii=False))


def run_main(function):
    try:
        function()
    except (OSError, ValueError, RuntimeError) as error:
        print(json.dumps({"ok": False, "error": str(error)}, ensure_ascii=False), file=sys.stderr)
        raise SystemExit(1)


@contextlib.contextmanager
def new_bundle(destination):
    """Publish a complete new directory, never overwrite a prior result."""
    destination = Path(destination).absolute()
    if destination.exists():
        raise FileExistsError("Output already exists: " + str(destination))
    destination.parent.mkdir(parents=True, exist_ok=True)
    staging = Path(tempfile.mkdtemp(prefix=".paper-ingest-", dir=destination.parent))
    try:
        yield staging
        if destination.exists():
            raise FileExistsError("Output appeared during conversion: " + str(destination))
        staging.rename(destination)
    finally:
        if staging.exists():
            shutil.rmtree(staging)
