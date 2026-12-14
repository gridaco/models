# Schema changelog

Authored history of the catalogue's public contract: fields, validation rules and
their meanings. Model additions, provider coverage and price changes belong in
the generated [snapshot release notes](https://github.com/gridaco/models/releases).

Entries are grouped by schema major, newest first. Entry dates identify when a
change was documented; tagged releases establish when a snapshot was published.
An entry linked to an open PR does not mean the change has been released. See
[Maintaining this log](#maintaining-this-log) for contributor requirements.

## Schema v2

### 2026-12-14 — Agent client release

References [issue #79](https://github.com/gridaco/models/issues/79).

**Change** adds an optional `client_version` object on an agent. Its `version`
records a stable release including the patch. Its `source_url` identifies that
release. The Codex card uses the matching OpenAI GitHub release.

**Compatibility** is additive within v2. Existing documents remain valid. Omission
means unknown. Per-selector `minimal_client_version` keeps its original meaning.

**Migration** requires strict readers to admit the new agent field before
adopting populated records. Use the schema from the same snapshot. Treat the
observed release as a candidate for compatibility testing. Account discovery
determines availability.

### 2026-12-13 — Codex selector minimum client version

References [issue #76](https://github.com/gridaco/models/issues/76) and
[PR #77](https://github.com/gridaco/models/pull/77).

**Change** adds optional `minimal_client_version` to Agent Models selector records.
For Codex, this preserves the minimum version published for the exact selector
as a string of three dot-separated numeric components. The selector's `source_url`
covers the value. Omission means unknown.

**Compatibility** is additive within schema v2. Existing cards, canonical IDs,
exact selector keys, and service tiers retain their meanings.

**Migration** uses the updated `schemas/agents.schema.json` with `agents.json` from
the same snapshot. The previous closed selector schema rejects records that carry
the new field. Compare version components numerically and use live discovery for
account availability.

### 2026-11-21 — Agent Models catalogue

References [issue #64](https://github.com/gridaco/models/issues/64) and
[PR #65](https://github.com/gridaco/models/pull/65).

**Change** adds `agents.json` and `schemas/agents.schema.json`. The `agents` map holds one
card per agent, linking exact primary model selectors to canonical `text.catalog` IDs.
Each selector has a first-party source. Its optional `service_tiers` map records
Fast and Ultrafast on that same selector, with the exact native `service_tier`
value and its source. Omitted tiers are unrecorded. Agent IDs, model selectors,
and native service tier values reject whitespace.

**Compatibility** is additive within schema v2. The Agent Models schema is a
separate contract and supports an empty `agents` map.

**Migration** is optional. Use `agents.json` from the same pinned snapshot
as `models.json` when resolving canonical model IDs. Use the agent's live discovery
for the active account's choices.

### 2026-11-19 — Text bindings may describe Fast offerings and modes

References [issue #53](https://github.com/gridaco/models/issues/53) and
[PR #54](https://github.com/gridaco/models/pull/54).

**Change** adds optional `offerings` and `modes` on text provider bindings. A
dedicated Fast call ID has its own offering record linked to its canonical model.
Same-ID Fast uses `modes.fast` with a provider request selector. The records carry
their own sourced serving terms. Existing input endpoints retain their meaning.
Generation rejects non-finite numbers, including in nested request selectors,
before writing catalogue JSON.

**Compatibility** is additive. Existing cards continue to validate, and the
previous v2 schema accepts the new optional binding fields. The v2 envelope,
model IDs and existing binding and price fields retain their meanings.

**Migration** is optional for consumers using existing fields. Consumers that
offer exact provider-ID lookup can index dedicated `offerings` by provider and
call ID. Consumers that display same-ID Fast should read `modes.fast` on the base
binding. Review compatibility before defining additional modes.

### 2026-11-15 — Decision offerings may omit an underlying model

Reference: [#44](https://github.com/gridaco/models/pull/44).

**Change:** `decision_card.underlying_model` is optional. It continues to record
the canonical identity of a documented underlying model when present, with the
existing nonempty-string constraint. Omission means no relationship is recorded;
it does not infer a parent, a self-reference or inherited chat capabilities.

The validation change is:

```diff
- "required": ["vendor", "underlying_model", "providers"]
+ "required": ["vendor", "providers"]
```

**Compatibility:** breaking for v1 readers that require this relationship. The
new validator accepts cards with the relationship retained, but a newly emitted
card without it fails the old v1 validator. The Models `$schema`, both schema
`$id`s and release/package major move to v2. Labs retain their record shape and
follow the same release major.

`decision.models` remains semantic grouping, not a shared execution protocol.
Provider request/result contracts, uncertainty meanings, usage and prices remain
independent. No new primitive set, model card or published rate is introduced.

#### Migrating from schema version 1

Before selecting a v2 snapshot, update your Models validator and allow decision offerings
to omit `underlying_model`. The Models `$schema` value and the Models and Labs schema
`$id` values use v2 identifiers. Keep the reader, schemas, and data on the same snapshot.

Existing npm `^1` ranges and CDN `@1` URLs stay on version 1. You can also pin a version 1
snapshot directly.

```text
https://github.com/gridaco/models/releases/download/v1.20261113.1/models.v1.json
https://cdn.jsdelivr.net/npm/@grida/ai-models@1.20261113.1/models.json
```

GitHub's `latest` follows new releases across schema majors. When it moved to v2,
`releases/latest/download/models.v1.json` and the corresponding v1 labs and schema assets
stopped resolving. Use a v1 tag to stay on v1, or switch the reader and asset filenames
to v2 together.

## Schema v1

Version 1 predates this authored log. Its contract history remains in the
[tagged snapshots and release notes](https://github.com/gridaco/models/releases)
and [schema Git history](https://github.com/gridaco/models/commits/main/catalogue/schemas).
This log starts with the v2 transition rather than reconstructing an incomplete
history of v1 changes.

## Maintaining this log

Update this file in the same PR as a public contract change, including compatible
extensions. This covers added/removed fields, requiredness, types, enum values,
constraints and field meanings, plus consumer-visible validation or generation
behavior implemented outside the JSON Schemas. A new model fitting the existing
contract needs no entry.

Keep each entry short: state the field/rule and before/after behavior, whether
the change is breaking, the consumer action needed (or why none is needed), and
the PR link. Add dated entries under the relevant schema major; changing snapshot
dates or counters does not create another entry. Follow the catalogue's existing
[versioning rules](https://github.com/gridaco/models/blob/main/catalogue/README.md#rules)
for a breaking change.

Exclude model facts, model/provider additions, rates, provenance-only corrections,
tooling-only refactors and formatting-only changes. Preserve published history;
make corrections explicit instead of silently rewriting an earlier contract's
meaning.

The PR check compares JSON content under `catalogue/schemas/` and requires a
non-whitespace changelog update when that content changes, including schema
additions or removals. It ignores JSON formatting and object-key order. This
check cannot judge prose accuracy or detect every behavioral change outside the
schemas: contributors and reviewers must check those changes against this log.
