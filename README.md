# Kodi-Box Repository

Public Kodi addon repository hosted at **https://kodi-box.github.io/**.

---

## Step 1: Install the Kodi Addon (Just Like Umbrella)
1. Open Kodi → **Settings → File Manager → Add Source**
2. Enter URL: `https://kodi-box.github.io/` and name it `kodi-box`
3. Go to **Add-ons → Install from zip file** → select `kodi-box` → click **`repository.kodibox-1.0.0.zip`**
4. Go to **Install from repository → Kodi-Box Repository → Services** → install **Fire TV Native Input & QR Keyboard**

---

## Step 2: Install the Fire TV Native Helper APK (For Native Keyboard & Alexa Voice)
Kodi repositories can only install Python addons, not Android APKs. To get Fire TV's native on-screen keyboard, remote keys, Alexa voice dictation, and Fire TV mobile app keyboard inside Kodi, sideload the tiny helper APK:

### Option A — Using Fire TV "Downloader" App (No PC Needed)
1. On Fire TV, go to **Settings → My Fire TV → Developer Options → Install unknown apps** → turn **ON** for **Downloader**
2. Open the **Downloader** app on your Fire TV
3. Enter the direct APK release URL:
   ```
   https://github.com/kodi-box/kodi-firetv-input/releases/download/v1.0.0/firetv-kodi-input-helper-v1.0.0.apk
   ```
4. Click **Go** → **Install** → **Done** (no need to open the app — Kodi launches it automatically whenever a keyboard opens!)

### Option B — Using ADB from a Computer
```bash
adb connect <FIRETV_IP>:5555
curl -LO https://github.com/kodi-box/kodi-firetv-input/releases/download/v1.0.0/firetv-kodi-input-helper-v1.0.0.apk
adb install -r firetv-kodi-input-helper-v1.0.0.apk
```

> **No APK?** You can still use the Kodi addon by itself: open the addon's **Configure** settings and switch **Input Mode** to **QR Code Overlay Only** to scan & type/speak from your phone.

---

## Included Addons
- **Fire TV Native Input & QR Keyboard (`service.firetv.input`)** — source & releases at [kodi-box/kodi-firetv-input](https://github.com/kodi-box/kodi-firetv-input)

## Updating / Adding New Addons
```bash
python3 generate_repo.py /path/to/service.firetv.input [/path/to/another.addon ...]
git add -A && git commit -m "Update repository" && git push
```
