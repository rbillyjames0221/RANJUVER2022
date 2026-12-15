# RAN Studio asset review

Open [index.html](index.html) in a browser from a local checkout. Select **Open report**
and choose `accessories.json`, `roster.json` or `corpus.json` from the unzipped audit results.
The viewer reads a local file and works offline. It has no server connection or account access.

- Open `accessories.json` to inspect a mount bone and the links between players,
  accessory skeletons, animation pairs, slots and mesh files. Filter **Reference gaps**
  for missing, ambiguous or mismatched references. **Needs review** includes
  partially decoded links. Search by bone name, filename or dependency.
  See the [accessory audit](../docs/godotport/29_ACCESSORY_AUDIT.md) to regenerate this report.
- Choose **Reference gaps** for missing character dependencies. Search by source filename
  or a missing reference such as `w_cos_snake_hand02.cps`. Select a row to see
  skeleton, equipment slots and paired CFG/BIN paths. **Direct paths found** only
  means those files are indexed. Their contents and transitive dependencies may still fail.
- Choose **Failed** or **No decoder** in the corpus report to separate errors from
  unsupported formats. A generated output may be intermediate metadata or a preview.
  Output hashes refer to the converter's build directory, which is separate from the report.
- Use **Add to review** to collect entries. **Saved** filters the current selection.
  **Save review list** downloads the selected paths, source hashes, failures and missing
  references as JSON. Export the list before opening another report or closing the page.

## Regenerate the roster

From a pointer checkout at the repository root, fetch only CHF objects into Git's cache.
Keep the original client files unchanged.

```sh
git lfs fetch --include='RanClient/RAN EP7/data/skinobject/*.[cC][hH][fF]' --exclude='' origin HEAD
python -m RanStudio.roster --objects .git/lfs/objects --out ../roster.json
```

Alternatively, pass `--overlay` pointing to a separately hydrated RanClient tree.
Use a new output filename for each run. The tool checks LFS sizes and SHA-256
hashes, rejects ambiguous names and reports zero-byte sources separately.

This is the first read-only catalog and review module. Legacy content editing,
revision approval, publishing, role-based server administration and write-back
are still open. Keep the original editors available.
