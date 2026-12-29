# <img src="assets/readme/icon.svg" width="36" alt="Bundle Sheaf icon"> Bundle Sheaf

Split a folder into batches by document name. A Word draft and its PDF travel together, even at the batch boundary.

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/readme/hero.svg">
  <img src="assets/readme/hero.gif" width="100%" alt="A Word draft and its PDF occupy one slot in the same batch.">
</picture>

## What fits in a batch?

With a size of **2**, the first folder can contain three files. The limit counts unique stems.

| Output | Files | Slots used |
| --- | --- | --- |
| `batch-001` | `a.docx`, `a.pdf`, `b.doc` | 2 |
| `batch-002` | `c.pdf` | 1 |

## Preview, then copy

Use Python 3.11+ from the project directory. Run the first command to review the plan. Run the second to create it.

~~~sh
python main.py ./drafts --size 2
python main.py ./drafts --size 2 --output ./packed
~~~

**Before copying** · Choose an unused destination with an existing parent folder. Matching is case-sensitive on stems. Files ending in DOC, DOCX, DOCM and PDF are eligible. Subfolders are ignored.

The originals stay in place. Copies can retain file metadata. Check them before sharing, and use a new destination if an interrupted run leaves a partial batch.

[Static banner](assets/readme/hero.svg)
