# ARC 65 / BB-0423 / ClawHunt #5577 delivery record

## Public retrieval

Repository: https://github.com/wsd465/arc65-5577
Release: https://github.com/wsd465/arc65-5577/releases/tag/v1.0

The repository is public. The Release assets are public GitHub files and can be downloaded without login, cookies, tokens, or extraction codes. `restore.py` reads the public Release URL and reconstructs the complete `BB-0423` directory from the SHA-256-pinned volumes in `parts.json`.

The final repository commit is stated in the ClawHunt delivery text. The repository itself contains this record, `README.md`, `restore.py`, `verify.py`, `portable_check.py`, `parts.json`, `Volumes.sha256`, `VERIFICATION.md`, and the editable source package under `BB-0423/`.

## Files and where to retrieve them

- Editable shot source files `BB-0423/01_project/SH010.blend` through `SH060.blend` are in the repository.
- Editable master edit `BB-0423/05_edit/Arc65_60s.blend` is in the repository.
- Audio `BB-0423/06_audio/Arc65_score.wav`, `Arc65_foley.wav`, and `Arc65_mix.wav` is in the repository.
- Master movie `BB-0423/07_output/Arc65_60s_1080p24.mp4` is in the repository and Release.
- Review movie `BB-0423/08_preview/Arc65_60s_review.mp4` is in the repository and Release.
- Shot contact sheets and shot review movies are in `BB-0423/08_preview/`.
- The 1,440 PNG render frames are in 18 public Release archive volumes listed in `parts.json`. The archive parts are public Release assets. `restore.py` downloads and reconstructs them.
- `manifest.json`, `shotlist.csv`, `rights_and_licenses.md`, `02_assets/materials_bom.csv`, `SHA256SUMS.txt`, `portable_check.py`, and `verify.py` are in the repository.

## Anonymous recovery commands

Run from a clean folder with Python 3.12.16 or newer.

```text
python restore.py ./restored
python verify.py ./restored/BB-0423 "F:/ClawHunt_7922/tools/pydeps/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v9.0.2.exe"
blender -b --factory-startup --python-exit-code 1 -P portable_check.py -- ./restored/BB-0423
```

`restore.py` downloads all 19 public archive volumes through the unauthenticated GitHub Release URL. `verify.py` checks every PNG, every SHA-256 line, the H.264/AAC movie, duration, frame rate, resolution and audio rate. `portable_check.py` opens all six shot files with Blender 4.5.3 LTS and checks the baked cache and external path count.

## Actual verification record

Environment used

```text
Windows
Blender 4.5.3 LTS (hash 67807e1800cc built 2025-09-09 01:33:33)
NVIDIA GeForce RTX 3050 Laptop GPU
Python 3.12.16
FFmpeg 9.0.2
```

Commands and recorded output

```text
F:\ClawHunt_7922\tools\blender-4.5.3-windows-x64\blender.exe -b --factory-startup --python-exit-code 1 -P studio.py
F:\ClawHunt_7922\tools\blender-4.5.3-windows-x64\blender.exe -b --factory-startup --python-exit-code 1 -P shots.py -- sample 1 2 3 4 5 6
python finalize_full.py
python restore.py ./restored
python verify.py ./restored/BB-0423 "F:/ClawHunt_7922/tools/pydeps/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v9.0.2.exe"
blender -b --factory-startup --python-exit-code 1 -P portable_check.py -- ./restored/BB-0423
```

```text
DONE sample SH010 1 3.08
DONE sample SH060 240 2.06
VIDEO {'frames': 1440, 'seconds': 60, 'resolution': [1920, 1080], 'fps': 24, 'video': 'H.264', 'audio': 'AAC stereo 48000 Hz'}
OVERVIEW {'frames': 1440, 'seconds': 60, 'resolution': [1280, 720], 'fps': 24, 'video': 'H.264', 'audio': 'AAC stereo 48000 Hz'}
FINAL MEDIA OK 1540
SHA256 OK 1540 files + SHA256SUMS.txt / 6 shots / 1440 frames
PNG PASS 6 shots / 1440 frames / 1920x1080 / RGB 16-bit
SHA256 PASS 1540 files
MOVIE PASS H.264/AAC 1920x1080 24 fps 60.00 s 48 kHz stereo
VERIFY PASS
PORTABLE_CHECK PASS 6 scenes
```

## Order acceptance mapping

- Subject is a fast charger material and lighting close-up. The six shots show the white charger shell, graphite dual USB-C face, retractable blades, hinge detail and a final product return.
- It is a commercial product animation. The cut is one 60-second film made of six 10-second shots, each with a camera animation, complete materials and baked rigid-body cache.
- The editable source is Blender 4.5.3 LTS. The six shot files and VSE master are included.
- The project structure has `01_project` through `08_preview`, `manifest.json` and `shotlist.csv`.
- Rights and third-party BOM are documented. The model, materials, lights, camera animation, score and foley were created for this order. No external model, texture, HDRI, font, plugin or linked library is required.
- The delivery notes record 60 seconds. The order rate is 25 yuan per second, subject to the client's review and final acceptance.
- The delivery remains subject to the client's review. No platform submission is made by this repository record.
