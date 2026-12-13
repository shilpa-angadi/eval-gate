# Changelog

2026-12-13 | initial build | dependency-free eval gate: evaluate a results JSON against per-metric min/max thresholds (bare number = minimum), missing metric fails the gate. Shipped as a GitHub composite Action (installs from its own checkout, no PyPI needed), a CLI (evalgate check) and a pip package (stdlib only). CI: lint / test (3.10+3.12+3.13) / action (dogfood on examples) / build (uv build + twine check) / attribution / secrets.
