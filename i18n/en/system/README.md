# System

This folder gathers the protocol, rules, templates and optional checks of Nexo.

- [How to use Nexo](how-to-use-nexo.md) defines the everyday flow for reading, updating and publishing.
- [Conventions](conventions.md) defines identity, metadata, history and links.
- [Classification guide](classification-guide.md) helps you choose a main home.
- [Original files](original-files.md) explains how to keep and link documents.
- [Getting started](getting-started.md) walks you through preparing a private copy.
- [Note template](templates/note.md), [project template](templates/project.md) and [decision template](templates/decision.md) offer starting points.

## Optional utilities

- [Structural validator](scripts/validate_nexo.py) checks structure, metadata and local links.
- [Development dependencies](requirements-dev.txt) prepare the check with Python 3.12.
- [Validator tests](tests/test_validate_nexo.py) and [acceptance tests](tests/test_acceptance.py) cover synthetic cases.
- [Manual workflow](../.github/workflows/validate.yml) runs the checks from GitHub Actions when explicitly requested.
- [Public base verification](verification.md) describes the evidence for this distribution.

These utilities are optional aids. They do not replace reading sources and do not prove that a note is true.
