# Publication verification

Checked 11 December 2026 from a Git clone containing tracked files only.

- 29 tests passed; two retained-artifact audits skipped because their observation-level local data files are intentionally excluded.
- Fixed the partial-artifact check so source-only installation does not fail when a committed manifest exists without its private data bundle. The full audit still runs when all required files are available.
- Historical full-workspace evidence records 31 passed; this is distinct from the public clone result.
- Full paper-scale sweeps, exact data-vintage replication, and the blocked source-paper review remain incomplete. See acceptance_audit.md.

The front-page README is concise; project-guide.md preserves the previous detailed explanation. No experimental result was regenerated or changed for publication.
