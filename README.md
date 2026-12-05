# Kodi-Box Repository

Public Kodi addon repository hosted at **https://kodi-box.github.io/**.

## Install in Kodi (Just Like Umbrella / Other Public Repos)
1. Open Kodi → **Settings → File Manager → Add Source**
2. Enter URL: `https://kodi-box.github.io/` and name it `kodi-box`
3. Go to **Add-ons → Install from zip file** → select `kodi-box` → click **`repository.kodibox-1.0.0.zip`**
4. Go to **Install from repository → Kodi-Box Repository → Services** → install **Fire TV Native Input & QR Keyboard**

## Included Addons
- **Fire TV Native Input & QR Keyboard (`service.firetv.input`)** — source & optional Fire TV Helper APK at [kodi-box/kodi-firetv-input](https://github.com/kodi-box/kodi-firetv-input)

## Updating / Adding New Addons
```bash
python3 generate_repo.py /path/to/service.firetv.input [/path/to/another.addon ...]
git add -A && git commit -m "Update repository" && git push
```
