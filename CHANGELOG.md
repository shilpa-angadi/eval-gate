# Changelog

2026-12-14 | README.md, demo/demo.tape, examples/thresholds-strict.json | Added a terminal demo GIF (vhs, light theme) showing a passing run then a failing run against tighter thresholds; published to the demo-media branch and embedded in the README. Added examples/thresholds-strict.json so the failing run is reproducible.

2026-12-13 | initial build | dependency-free eval gate: evaluate a results JSON against per-metric min/max thresholds (bare number = minimum), missing metric fails the gate. Shipped as a GitHub composite Action (installs from its own checkout, no PyPI needed), a CLI (evalgate check) and a pip package (stdlib only). CI: lint / test (3.10+3.12+3.13) / action (dogfood on examples) / build (uv build + twine check) / attribution / secrets.
