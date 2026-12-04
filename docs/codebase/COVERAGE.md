# Documentation coverage and limits

## Verified inventory

- Source: 3,401 tracked files, 101 directories (including root). The locally extracted archive's Git subtree matches the imported source exactly.
- Client: 55,950 tracked files, 57 directories (including root). Git API recursive tree was not truncated.
- Total: 59,351 tracked files, 158 directories. Inventory docs include every direct file name and directory; Git does not track empty directories. Blob sizes are not LFS object sizes.
- Root import workflow and .gitattributes are repository infrastructure, not runtime code.

## Implementation coverage

The authored architecture and formula pages identify confirmed source lines and key connections. The automatic reference scans tracked source and project files, extracts syntax evidence and produces one reference per code file, source/asset candidate relationships, and project/config inventories. The generator reports scan counts, parser errors, unresolved/ambiguous references, LFS pointer counts and unhydrated assets. Its workflow result and generated coverage page must be checked separately.

## What is not proven

- A syntax scanner does not resolve C++ overloads, virtual dispatch, indirect calls, macro expansion, conditional compilation, or generated build code. Candidate symbol links may be false positives or incomplete.
- A file-name inventory is not semantic analysis of every binary texture, mesh, sound, proprietary data file, backup or DLL. LFS metadata is not asset decoding. SQL backups require isolated restoration.
- Exact runtime values depend on active project configuration, regional flags, game data, database and server configuration. No build, gameplay, visual or protocol tests were performed.
- Third-party bundled code, generated resources and all formulas are indexed where text is available; a manually verified explanation of every source statement is not claimed. No credential values or database contents should be copied into public documentation.

## Refresh and validate

Run the codebase reference workflow or use the generator locally with Python and its documented dependencies. Review the generated coverage and parser issues. Check source tree hashes against the intended snapshot. Compare the complete tracked-path inventories if content changes. Treat this as an evolving engineering reference rather than a runtime certification.
