#!/usr/bin/env python3
"""Generate Kodi repository zips, zips/addons.xml, and zips/addons.xml.md5.

Usage:
    python3 generate_repo.py [/path/to/addon_dir ...]

Always includes ./repository.kodibox plus any additional addon directories passed
as arguments (or already zipped under ./zips/).
"""

import hashlib
import os
import shutil
import sys
import xml.etree.ElementTree as ET
import zipfile

ROOT = os.path.dirname(os.path.abspath(__file__))
ZIPS_DIR = os.path.join(ROOT, "zips")


def read_addon_xml(addon_dir: str) -> tuple:
    xml_path = os.path.join(addon_dir, "addon.xml")
    with open(xml_path, "r", encoding="utf-8") as f:
        raw = f.read()
    root = ET.fromstring(raw)
    addon_id = root.attrib["id"]
    version = root.attrib["version"]
    # Strip XML declaration line if present
    lines = [line for line in raw.splitlines() if not line.strip().startswith("<?xml")]
    cleaned = "\n".join(lines).strip()
    return addon_id, version, cleaned


def zip_addon(addon_dir: str, addon_id: str, version: str) -> str:
    target_dir = os.path.join(ZIPS_DIR, addon_id)
    os.makedirs(target_dir, exist_ok=True)
    zip_name = f"{addon_id}-{version}.zip"
    zip_path = os.path.join(target_dir, zip_name)

    parent = os.path.dirname(os.path.abspath(addon_dir))
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for dirpath, dirnames, filenames in os.walk(addon_dir):
            dirnames[:] = [d for d in dirnames if d not in ("__pycache__", ".git")]
            for fn in sorted(filenames):
                if fn.endswith((".pyc", ".pyo", ".DS_Store")):
                    continue
                full = os.path.join(dirpath, fn)
                arcname = os.path.relpath(full, parent)
                zf.write(full, arcname)

    return zip_path


def main():
    os.makedirs(ZIPS_DIR, exist_ok=True)
    addon_dirs = [os.path.join(ROOT, "repository.kodibox")]
    for arg in sys.argv[1:]:
        addon_dirs.append(os.path.abspath(arg))

    xml_entries = []
    repo_zip_path = None

    for addon_dir in addon_dirs:
        addon_id, version, cleaned_xml = read_addon_xml(addon_dir)
        zip_path = zip_addon(addon_dir, addon_id, version)
        print(f"Packaged {addon_id} v{version} -> {zip_path}")
        xml_entries.append(cleaned_xml)
        if addon_id == "repository.kodibox":
            repo_zip_path = zip_path
            # Also place repo zip at web root for Kodi File Manager
            root_copy = os.path.join(ROOT, os.path.basename(zip_path))
            shutil.copy2(zip_path, root_copy)
            print(f"Copied repo zip to {root_copy}")

    addons_xml = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<addons>\n'
    addons_xml += "\n".join(xml_entries)
    addons_xml += "\n</addons>\n"

    addons_xml_path = os.path.join(ZIPS_DIR, "addons.xml")
    with open(addons_xml_path, "w", encoding="utf-8") as f:
        f.write(addons_xml)

    md5_hex = hashlib.md5(addons_xml.encode("utf-8")).hexdigest()
    md5_path = os.path.join(ZIPS_DIR, "addons.xml.md5")
    with open(md5_path, "w", encoding="utf-8") as f:
        f.write(md5_hex)

    print(f"Generated {addons_xml_path} (md5={md5_hex})")


if __name__ == "__main__":
    main()
