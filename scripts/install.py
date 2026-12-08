#!/usr/bin/env python3
"""Install the bundled skill offline; protect existing files by default."""
import argparse
import hashlib
import os
from pathlib import Path
import shutil
import tempfile
import uuid
from datetime import datetime

NAME = "english-paper-writing"


def manifest(path):
    result = {}
    for p in path.rglob("*"):
        if p.is_symlink():
            raise RuntimeError("Linked files are not supported: " + str(p))
        if p.is_file():
            result[p.relative_to(path).as_posix()] = hashlib.sha256(p.read_bytes()).hexdigest()
    return result


def linked(path):
    if path.is_symlink():
        return True
    if os.name == "nt" and path.exists():
        return bool(getattr(path.lstat(), "st_file_attributes", 0) & 0x400)
    return False


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", type=Path, default=Path.home() / ".agents" / "skills", help="Parent directory containing skills")
    parser.add_argument("--replace", action="store_true", help="Back up an existing skill before replacing it")
    args = parser.parse_args()
    source = Path(__file__).resolve().parents[1] / "skills" / NAME
    parent = args.target.expanduser().absolute()
    dest = parent / NAME
    if not (source / "SKILL.md").is_file():
        parser.exit(1, "Missing bundled SKILL.md; extract the complete repository first.\n")
    if linked(dest):
        parser.exit(1, "Destination is a link/junction; update its target manually.\n")
    if dest.exists() and not args.replace:
        parser.exit(1, "Destination already exists. Review it first, then use --replace if appropriate.\n")
    if dest.exists() and not dest.is_dir():
        parser.exit(1, "Destination exists and is not a directory.\n")
    src_resolved = source.resolve()
    dest_resolved = dest.resolve()
    if src_resolved == dest_resolved or src_resolved in dest_resolved.parents or dest_resolved in src_resolved.parents:
        parser.exit(1, "Source and destination overlap; choose another skills directory.\n")
    parent.mkdir(parents=True, exist_ok=True)
    expected = manifest(source)
    # tempfile keeps the staging directory on the destination filesystem.
    with tempfile.TemporaryDirectory(prefix=".skill-stage-", dir=parent) as temporary:
        staged = Path(temporary) / NAME
        shutil.copytree(source, staged)
        if manifest(staged) != expected:
            raise RuntimeError("Copied files failed SHA-256 verification")
        backup = None
        if dest.exists():
            backup_root = parent.parent / "skill-backups"
            backup_root.mkdir(parents=True, exist_ok=True)
            stamp = datetime.now().strftime("%Y%m%d-%H%M%S") + "-" + uuid.uuid4().hex[:8]
            backup = backup_root / (NAME + "-" + stamp)
            dest.rename(backup)
        try:
            staged.rename(dest)
        except Exception:
            if backup is not None and not dest.exists():
                backup.rename(dest)
            raise
    if manifest(dest) != expected:
        raise RuntimeError("Installed files failed verification; retain the backup")
    print("Installed:", dest)
    if backup is not None:
        print("Previous version saved:", backup)
    print("Invoke with $english-paper-writing. Restart your client if the skill is not listed.")


if __name__ == "__main__":
    main()
