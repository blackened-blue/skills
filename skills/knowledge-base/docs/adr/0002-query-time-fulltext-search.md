# Query-time full-text search, no stored index until the KB reaches thousands of entries

`index.py search` matched only titles/tags/ids, returning "No matches" for terms present throughout entry bodies (S3, Redis, OpenSearch), forcing manual grep fallbacks and understating the retrieval hit rate. We decided `search` scans entry bodies at query time, ranking title/tag/description matches above body matches and showing matched-line snippets. Retrieval Step 1 is amended: a title miss is not a miss — the body scan is part of Step 1 automatically.

## Considered Options

- **Inverted index in `_index.json`** — faster at scale but adds state that can go stale and needs a mixed Thai/English tokenizer; not worth it at ~100 files where a full scan is sub-second. **Deliberate threshold: switch to an inverted index when the KB grows to thousands of entries.** Do not "fix" the missing index before that point.
- **Embeddings / semantic search** — rejected: external dependency, breaks the skill's self-contained scripts.
