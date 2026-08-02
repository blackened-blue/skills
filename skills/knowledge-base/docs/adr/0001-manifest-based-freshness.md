# Manifest-based freshness instead of mtime-only or content hashing

mtime-only freshness reported "KB is current" while a workspace had silently jumped a whole version (a folder copy preserved mtimes and an entire new repository appeared) — the exact event the proactive-update triggers exist to catch. We decided `index.py` writes a manifest (`.knowledge/_manifest.json`) after every successful capture — per-file path/size/mtime over the approved source scope, the top-level directory list, and content hashes for a small set of sentinel files (version markers such as `package.json`, `*.sln`, `appsettings.json`, release folders) — and `freshness` diffs the live workspace against it.

## Considered Options

- **Full content hashing** — most precise, but slow on large codebases and unnecessary: the manifest diff catches file additions/removals/changes even when mtimes lie, which was the real failure mode.
- **Git-based detection** — unusable as a default: workspaces are frequently not git repositories at the top level, and Knowly must not assume git.

## Shipped-vs-decided deviation (noted 2026-07-06)

The sentinel list shipped as `package.json`, `*.sln`, `appsettings.json`, `*.csproj` (`SENTINEL_PATTERNS` in `scripts/index.py`). `*.csproj` replaced this decision's release-folder names because sentinels hash *file contents* and a folder name has none — the release-folder version signal is carried by the manifest's per-file diff instead. The "sentinel patterns overridable in `config.md`" part was specified but never implemented. The code is authoritative on both points.

## Consequences

Freshness output becomes an explainable delta (added/removed/changed paths), which feeds the proactive-update triggers directly. The manifest must be regenerated on every capture; a stale manifest reports false drift, so capture completion and manifest write are one atomic step.
