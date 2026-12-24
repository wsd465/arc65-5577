# ARC 65 / BB-0423 / #5577

Editable Blender product-animation delivery for a 65 W dual USB-C fast charger.

## Fixed versions

- Blender 4.5.3 LTS
- Cycles, 16 samples, AgX Medium High Contrast
- 1920x1080, 24 fps, 60 seconds
- Six shots, 240 frames each, total 1,440 frames

## Repository contents

`BB-0423/01_project/` contains six editable shot files. `BB-0423/05_edit/Arc65_60s.blend` is the editable Blender Video Sequencer master. `BB-0423/06_audio/` contains the original score, foley and mix. `BB-0423/07_output/` contains the master movie. `BB-0423/08_preview/` contains review movies and contact sheets. Frame archives are attached to the GitHub Release and are reconstructed by `restore.py`.

## Anonymous recovery

Download every asset from the release page, place them beside `restore.py`, then run

```text
python restore.py ./restored
python verify.py ./restored/BB-0423
```

The scripts use public GitHub URLs only. They do not require an account, token, cookie or extraction code. `parts.json` records every archive and part SHA-256.

## Verification environment

The delivery was rendered and checked on Windows with Blender 4.5.3 LTS, NVIDIA GeForce RTX 3050 Laptop GPU, Python 3.12.16 and FFmpeg 9.0.2. `verify.py` checks the exact frame count, PNG dimensions and bit depth, SHA-256 manifest, movie duration, codec, audio rate and all six source scenes.
