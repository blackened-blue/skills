# Intentional entry series are declared with a `consistency-group` frontmatter field

The audit's same-type+classification warning flagged 21 entries that were deliberate series (per-service architecture entries, per-schema data dictionaries) on every run, burying any real duplicate-fact signal. We decided intent is declared in the entries themselves via a `consistency-group` frontmatter field; the audit suppresses warnings within a declared group and continues to flag undeclared collisions and cross-group collisions.

## Considered Options

- **Suppression list in `config.md`** — rejected: separates intent from the files it describes and goes stale as entries are added; the frontmatter field is self-documenting and travels with the entry.

## Consequences

`metadata-schema.md` gains a field, and existing series need a one-time backfill. A declared group is also a reviewer hint: entries in one group are expected to share structure.
