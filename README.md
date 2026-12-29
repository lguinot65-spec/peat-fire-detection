# peat-fire-detection

This project uses drones and probes with sensors to detect peat fires early in peat-dense areas, with the goal of reducing haze. A drone with a thermal camera flags likely hotspots, and probes dropped into the ground confirm fires burning underground.

## Research Question
Do drone-dropped probes catch deep peat fires that thermal imaging alone misses, and below what depth does thermal imaging stop being reliable?

## Status
- Phase 1 is a simulation
- inspect_frame.py loads an image as a grid of brightness values and counts the pixels above a threshold (tested on thermal drone images from Burke et al. 2019)
- Next: run it on thermal images from the FLAME datasets

## How to run
Needs numpy, pillow and matplotlib. Put an image in the same folder, change `path` to its name, then run `python inspect_frame.py`.
