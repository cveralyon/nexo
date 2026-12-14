# Decision template

Short decisions can live next to the topic. Use a document of its own inside its area or project when the decision is long or cited from several notes. If it is fully replaced, add `replaced_by` with the ID of the current note and update its status.

```markdown
---
id: n-<new-uuid-v4>
type: decision
status: active
updated: "YYYY-MM-DD"
summary: "<One sentence that describes the decision.>"
---

# <Concrete decision>

## Current decision

<What was decided, when and with what authority. An open proposal is not a confirmed decision.>

## Scope and reason

<What it covers and what evidence supports the criterion.>

## Alternatives considered

<Real alternatives evaluated and why this one was chosen.>

## Consequences and pending items

<Effects, limits and authorized actions still to carry out.>

## Significant changes

<Part that remains in force, decision replaced and matching links.>

## Related sources

<Date and retrievable provenance, or an honest description of the statement without a link.>

## Sources and files

<Optional section. Name, relevant date, purpose, direct link and available ID.>
```
