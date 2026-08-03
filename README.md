# Operation Skyshield

Operation Skyshield is an offline, deterministic 800×600 artillery-defense game built with Python 3.12.10 and Pygame 2.6.1. Aim the cannon, shoot down helicopters, parachutists, bombers, and bombs, and prevent six surviving landers from gathering on either side.

## Run

Create a Python 3.12.10 environment, then install and launch:

```console
python -m pip install .
python -m operation_skyshield
```

The window is fixed at 800×600. Use Left/Right to aim, Space to fire, Enter to start or restart, F3 for the diagnostic overlay, and Esc to exit.

For deterministic playback without importing Pygame:

```console
python -m operation_skyshield --headless --trace trace.jsonl --ticks 7200
```

Use `python -m operation_skyshield --help` for the complete frozen CLI grammar.

## Development

Install the exact test tooling, run the suite, and build a local wheel:

```console
SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy python -m pytest -q
python -m pip wheel . --no-deps --no-build-isolation --wheel-dir dist
python -m pip install --force-reinstall dist/operation_skyshield-1.0.0-py3-none-any.whl
```

Gameplay advances through an immutable 120 Hz fixed-step simulation. Rendering and live input are adapters around the standard-library-only core, and canonical resources are included in the wheel.

## Known limitations

This is a local MVP release. The optional external release-manifest argument is not a cryptographic trust root, and the release does not claim a certified exhaustive output fault-injection matrix. Use the pinned Python and Pygame versions above for reproducible local operation.
