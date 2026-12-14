# Conventions

## One home and one identity

Classify by main purpose using the [guide](classification-guide.md). Each matter keeps one home. Other areas link that note and keep only their own context. Search for the title, alternative names and related concepts before creating content.

Use descriptive lowercase names, without accents and with hyphens. Text keeps normal English. A small topic starts as a file with an explicit name. When it needs a folder, its main note keeps the identifier and the living content. The README of that folder becomes a short cover that links the main note and its details.

## Metadata

Every content note needs five fields. READMEs are covers without content metadata. Guides, templates and test files are exempt too.

```yaml
---
id: n-<new-uuid-v4>
type: topic
status: active
updated: "YYYY-MM-DD"
summary: "One sentence that describes the content."
---
```

- `id` carries `n-` and a new UUID v4. It is kept when the main topic is moved, split or renamed. New detail documents get their own ID.
- `type` accepts `topic`, `project`, `person`, `decision`, `idea`, `learning`, `experience` and `log`.
- `status` accepts `active`, `draft`, `in-progress`, `to-confirm`, `closed`, `archived` and `replaced`.
- `updated` identifies the edit and uses a quoted ISO date. It does not prove the whole content was verified.
- `summary` is one clear, nonempty sentence.
- `aliases`, optional, is a list of alternative names.
- `verified`, optional, is an ISO date. The body describes the scope and evidence of that check.
- `replaced_by`, optional, points to the existing ID of the note that fully replaces another. A partial replacement is explained next to the affected decision.

Generate an identifier with any tool that is safe for UUID v4. This example uses Python.

```bash
python -c 'import uuid; print("n-" + str(uuid.uuid4()))'
```

## Status, history and provenance

Correct the current status in place. Keep only the milestones needed to understand it. Git records every edit. When history gets in the way of reading, move it to `history/` inside the same home and link it from the current note.

Separate confirmed decisions, proposals, verified facts, reported data and hypotheses. Important facts carry date, source and scope. If no retrievable link exists, honestly record the date and context of the statement.

Short decisions live in the topic. A long decision, or one cited from several notes, can have its own document in `decisions/` inside its home. Intent, draft, sending, publication, payment and reconciliation are proven separately in their original systems.

## Sources and files

Use relative Markdown links for Nexo documents. Originals stay in the existing folders of Drive or your document archive. Keep name, relevant date, purpose, direct link and available ID. Read the file to support a conclusion. Finding its folder only proves location.

Each test from another date is an independent document. A correction also keeps a separate file and links the original. Earlier documents stay available. Reuse existing folders and create a subdivision only when a real file needs it.

Keep credentials and secrets out of the repository. Keep only relevant personal information in your private copy.

## Reading and size

A narrow question usually needs the [map](../START_HERE.md), one index and one or two notes. Go deeper into sources, history or other areas when the question needs it. Search discovers candidates. Reading by path on `main` confirms the version.

| Piece | Maintenance guidance |
| --- | --- |
| Root README | About 200 to 500 words |
| START_HERE | Up to about 700 words |
| Local index | Usually 100 to 350 words plus links |
| Current note | Preferably under 1,500 words |
| Large document | Consider splitting above 2,000 words or 30 KiB |
| Wide index | Consider grouping as it nears 40 entries |

Thresholds are guidance. Split by meaning. The validator can warn about large documents, wide indexes, local paths, future dates and notes with no route from the indexes. Warnings help maintenance and are not errors.

## Publish and check

Follow [how to use Nexo](how-to-use-nexo.md). Publish related changes together on `main`. Integrate remote progress and reread the affected parts before writing. Conflicts of meaning need an explicit resolution even when Git can merge the lines. Check the published text from the remote repository.
