# Public base verification

This record describes only the published reusable base. The area content starts empty and the test scenarios use synthetic data in temporary directories.

## Publication scope

The base keeps ten areas, the temporary inbox, selective reading, the common protocol, the living-document conventions, the classification and original-files guides, three templates and the local utilities. Each README works as a cover; personal notes are created in each user's copy. The template ships two editions, Spanish and English, and each copy chooses one before creating notes. This copy uses the English edition. The license of the base is [MIT](../LICENSE).

## Checks

On 6 October 2026 the full Spanish base was validated locally with Python 3.12.10 and the pinned dependencies, with zero errors, zero warnings and 60 passing tests on synthetic scenarios of stable identity, structural errors, note moves, preservation of originals and concurrency between temporary clones.

On 13 December 2026 the English edition was added with the same structure, guides, templates and covers, and English folders and metadata (`type`, `status`, `updated`, `summary`). The validator detects the edition from the `sistema/` or `system/` folder and applies its vocabulary. That day the suite passed NEXO_TESTS tests with Python 3.15 and the validator reported zero errors and zero warnings. In temporary clones each edition was applied exactly as documented. The English copy ended with NEXO_EN_FILES files, zero errors, zero warnings and its full suite passing. The language workflow was not run on GitHub Actions during this verification.

The [manual workflow](../.github/workflows/validate.yml) lets the owner of each copy repeat the checks, with Python 3.12, actions pinned by SHA, read permissions and a five-minute limit. It never runs on push, PR or schedule, and publishing a note requires no CI check.

## Later use

The public base can be shared and improved through forks. To keep personal memory, the [getting started guide](getting-started.md) explains how to create a private copy from the template. A public copy must never receive private data or links to personal originals.
