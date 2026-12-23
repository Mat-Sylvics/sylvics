# Finds files with exactly the same content in a folder and everything below it, and lists them in groups.
# It deletes nothing: you choose. Run: python "Find duplicate files.py" ~/Pictures
import hashlib
import sys
from collections import defaultdict
from pathlib import Path


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def main(root: Path) -> None:
    by_size: dict[int, list[Path]] = defaultdict(list)
    for p in root.rglob("*"):
        if p.is_file() and not p.name.startswith("."):
            by_size[p.stat().st_size].append(p)
    groups: dict[str, list[Path]] = defaultdict(list)
    for size, paths in by_size.items():
        if len(paths) > 1 and size > 0:          # only files of the same size can be the same
            for p in paths:
                groups[digest(p)].append(p)
    dupes = [g for g in groups.values() if len(g) > 1]
    wasted = sum(g[0].stat().st_size * (len(g) - 1) for g in dupes)
    for g in sorted(dupes, key=lambda g: -g[0].stat().st_size):
        print(f"\n{len(g)} copies, {g[0].stat().st_size / 1e6:.1f} MB each")
        for p in g:
            print("   ", p)
    print(f"\n{len(dupes)} groups; {wasted / 1e6:.0f} MB could be freed.")


if __name__ == "__main__":
    main(Path(sys.argv[1] if len(sys.argv) > 1 else ".").expanduser())
