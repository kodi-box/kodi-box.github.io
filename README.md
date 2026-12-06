# Kodi-Box Repository

Public Kodi addon repository hosted at **https://kodi-box.github.io/**.

Works on **Fire TV, Google TV, Android TV, Nvidia Shield, Windows, macOS, Linux, and Raspberry Pi** — **no sideloaded APK required**.

---

## Quick Install (4 Steps)
1. Open Kodi → **Settings → File Manager → Add Source**
2. Enter URL: `https://kodi-box.github.io/` and name it `kodi-box`
3. Go to **Add-ons → Install from zip file** → select `kodi-box` → install **`repository.kodibox-1.0.0.zip`**
4. Go to **Install from repository → Kodi-Box Repository → Services** → install **Fire TV Native Input & QR Keyboard**

---

## Included Addons
- **Fire TV Native Input & QR Keyboard (`service.firetv.input` v2.0.3)** — Built-in Fire TV-style dark keyboard with live autocomplete suggestions, on-key remote shortcuts (`≡ aA`, `» Space`, `« Delete`, `← Cancel`, `► Search`), and a side QR code for phone typing & voice dictation.
  - Source & releases: [kodi-box/kodi-firetv-input](https://github.com/kodi-box/kodi-firetv-input)

---

## Updating / Adding New Addons
```bash
python3 generate_repo.py /path/to/service.firetv.input [/path/to/another.addon ...]
git add -A && git commit -m "Update repository" && git push
```
