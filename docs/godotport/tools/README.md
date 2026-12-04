# Running the exhaustive registry generator

**This is a source inventory tool, not an asset converter.** It generates an E1 path-level disposition for **every tracked file** under RanSource and RanClient; even unfamiliar extensions appear as BLOCKED/UNMAPPED, not silently excluded. Source formats, ciphers, dynamic usage, binary references, exact editor menu commands and runtime equivalence are **not** established by path classification.

Run from a complete Git checkout (Git LFS hydration is **not needed** to enumerate):
~~~sh
python docs/godotport/tools/build_manifest.py --expect-baseline
~~~

Generated files:
- **generated/PORT_COVERAGE.json**: exact tree hashes, 3,401 source and 55,950 client counts, class/group/extension metrics, explicit unclassified paths, case-fold path collisions, one-row-per-file shard list.
- **generated/manifest/README.md**: link table of generated CSV shards.
- **generated/manifest/source__*.csv and client__*.csv**: all files with Git blob SHA, Git blob bytes (possibly an LFS pointer), proposed conversion/disposition and E1-only status.

Script uses git ls-tree -r -z -l HEAD (not the 1,000-entry-limited GitHub Contents listing). Optional on-worktree LFS pointer inspection records pointer OID/size only when the pointer is visible; a hydrated object may not be detectable without reading Git metadata, so NOT_PROVEN is not a negative statement. If the repo source/client SHA changes, --expect-baseline fails; rerun without that flag to assess new changes and approve a new baseline.

### Strict review mode

~~~sh
python docs/godotport/tools/build_manifest.py --strict-formats
~~~

Fails when paths remain UNMAPPED, but **passing this does not mean decoded**: every format still requires loader/source references, hydrated fixtures, byte-level parser versions, dependency graph, semantic roundtrip, rendering or logic parity and platform tests as specified in [00_EVIDENCE_AND_COMPLETENESS](../00_EVIDENCE_AND_COMPLETENESS.md).

### Automated regeneration

[.github/workflows/godotport-manifest.yml](../../../.github/workflows/godotport-manifest.yml) is triggered by changes to the generator or original source/client. It compares game tree hashes against the documented baseline, validates that every file is represented by a generated CSV row, and commits only generated documentation. Its success, GitHub Actions permissions and resulting commit must be verified; **creating the workflow file is not evidence that it ran**.

Do not edit generated CSV by hand. Write reviewer-owned format schemas, verified replacements and per-file fixtures separately and join by exact original path+blob hash. This avoids overwriting real format decisions when automatic registries are refreshed.
