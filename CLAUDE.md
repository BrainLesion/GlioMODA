# GlioMODA

Python package `gliomoda` (Poetry): glioma segmentation for BraTS-preprocessed images (co-registered to T1c, skull-stripped, registered to the SRI-24 atlas), see the data requirements in the README.

## Layout
- `gliomoda/`: package. `tests/`: pytest suite. `test.py`: usage example. `docs/source/`: Sphinx documentation. `CONTRIBUTING.md`.

## Commands
```bash
poetry install --with dev
poetry run pytest
poetry run flake8 . --select=E9,F63,F7,F82
```
Python ^3.10. Versions come from git tags (poetry-dynamic-versioning).

## Project-specific review points
- The model is trained on BraTS-preprocessed images, so a change of input handling (channel order, orientation, intensity scaling) changes results. Check it against the data requirements in the README.

## Rules for reviews and answers

- This repository is public, so everything you write here is public. Never quote patient data, credentials or private information about people.
- Claude only reviews and answers in this repository, it does not push to branches.
- Report problems that a change introduces and that you checked, with the file and line. Do not comment on formatting: it is done automatically by black (a maintainer comments `/format` on the pull request).
- Check the numerics of image code: array axes and orientation, voxel spacing, dtype and value range, and whether label maps stay integer-valued.
- Check that a change keeps the public API and the documented behavior (README, `docs/`) consistent, and that new behavior has a test.
