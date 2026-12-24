# Verification record

Environment used for the final delivery

- Windows 11
- Blender 4.5.3 LTS
- NVIDIA GeForce RTX 3050 Laptop GPU
- Python 3.12.16
- FFmpeg 9.0.2

Commands run

```text
F:\ClawHunt_7922\tools\blender-4.5.3-windows-x64\blender.exe -b --factory-startup --python-exit-code 1 -P studio.py
F:\ClawHunt_7922\tools\blender-4.5.3-windows-x64\blender.exe -b --factory-startup --python-exit-code 1 -P shots.py -- sample 1 2 3 4 5 6
python finalize_full.py
python restore.py ./restored
python verify.py ./restored/BB-0423
blender -b --factory-startup --python-exit-code 1 -P portable_check.py -- ./restored/BB-0423
```

Final recorded results

```text
DONE sample SH010 1 3.08
DONE sample SH060 240 2.06
VIDEO {'frames': 1440, 'seconds': 60, 'resolution': [1920, 1080], 'fps': 24, 'video': 'H.264', 'audio': 'AAC stereo 48000 Hz'}
OVERVIEW {'frames': 1440, 'seconds': 60, 'resolution': [1280, 720], 'fps': 24, 'video': 'H.264', 'audio': 'AAC stereo 48000 Hz'}
FINAL MEDIA OK 1540
EDIT_OK Arc65 | 60s MASTER 1440
```

The frame archives are attached to GitHub Release `v1.0`. `parts.json` contains every part SHA-256. `restore.py` downloads them anonymously and reconstructs `BB-0423`.
