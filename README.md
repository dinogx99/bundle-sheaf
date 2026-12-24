# Bundle Sheaf

Split a folder into batches while keeping each Word document and its PDF together.

## Quick start

Use Python 3.11+ in a fresh virtual environment. Run these commands from the project directory.

~~~sh
python main.py ./drafts --size 2
~~~

With **a.docx**, **a.pdf**, **b.doc** and **c.pdf**, the preview lists the first three files in batch-001 and c.pdf in batch-002. The limit counts unique stems, so a pair uses one slot.

Add **--output ./packed** to copy into a new directory. Its parent must exist and the output directory must be unused. File metadata may be preserved. Check copies before sharing.

Grouping is case-sensitive on stems, accepts DOC, DOCX, DOCM and PDF extensions and ignores nested folders. A failed copy can leave an incomplete output directory.
