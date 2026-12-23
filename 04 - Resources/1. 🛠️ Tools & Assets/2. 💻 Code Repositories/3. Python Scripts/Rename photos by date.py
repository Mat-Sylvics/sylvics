# Renames photos to the date they were taken (2025-06-14 09.32.11.jpg), so any folder sorts by time.
# Run first without --go to see what would change. Needs Pillow for camera dates (pip install pillow);
# without it, the file's modified date is used.
import argparse
from datetime import datetime
from pathlib import Path

PHOTO = {".jpg", ".jpeg", ".png", ".heic", ".tif", ".tiff"}


def taken(path: Path) -> datetime:
    try:
        from PIL import Image
        with Image.open(path) as im:
            raw = im.getexif().get(36867) or im.getexif().get(306)   # DateTimeOriginal, else DateTime
        if raw:
            return datetime.strptime(str(raw), "%Y:%m:%d %H:%M:%S")
    except Exception:
        pass
    return datetime.fromtimestamp(path.stat().st_mtime)


def main(folder: Path, go: bool) -> None:
    used: set[str] = set()
    for p in sorted(folder.iterdir()):
        if p.suffix.lower() not in PHOTO:
            continue
        stem = taken(p).strftime("%Y-%m-%d %H.%M.%S")
        name, n = stem + p.suffix.lower(), 1
        while name in used or ((folder / name).exists() and folder / name != p):
            n += 1
            name = f"{stem} ({n}){p.suffix.lower()}"
        used.add(name)
        if name != p.name:
            print(f"{p.name}  ->  {name}")
            if go:
                p.rename(folder / name)
    print("Done." if go else "Nothing renamed yet: add --go to do it.")


if __name__ == "__main__":
    a = argparse.ArgumentParser(description="Rename photos by the date they were taken.")
    a.add_argument("folder", type=Path)
    a.add_argument("--go", action="store_true", help="really rename")
    args = a.parse_args()
    main(args.folder, args.go)
