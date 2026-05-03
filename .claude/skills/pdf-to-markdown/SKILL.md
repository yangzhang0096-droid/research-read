---
name: pdf-to-markdown
description: Convert a PDF (default location data/inbox/) to Markdown via scripts/pdf_to_md.py. Trigger when the user asks to convert/parse/extract a PDF, or as the prerequisite step before summarization when the source is still a PDF.
---

# PDF → Markdown

## When to invoke

The user wants a PDF turned into Markdown. Phrases like:
- "convert this PDF" / "解析 PDF" / "把这个 PDF 转成 markdown"
- "处理 data/inbox/foo.pdf"

Also invoke automatically as the **prerequisite** when the user asks for a summary of a PDF and no corresponding `data/markdown/<name>.md` exists yet.

## How to do it

1. **Locate the input.** Default is `data/inbox/<name>.pdf`. If the user gave another path, use it.
2. **Check if the output already exists** at `data/markdown/<name>.md`. If yes, ask whether to skip (reuse), overwrite, or rename.
3. **Run the converter:**
   ```powershell
   python scripts/pdf_to_md.py "data/inbox/<name>.pdf"
   ```
   Output: `data/markdown/<name>.md` and `data/markdown/<name>_images/`.
4. **Report concisely:**
   - Output path
   - File size + line count (from script stdout)
   - Number of extracted images
   - One-line quality flag if obvious (see below)

## Quality flags to surface

After conversion, briefly inspect the output (first ~50 lines + grep for math markers):
- **Mostly-empty / garbled** → likely a scanned/image PDF. Tell the user this script does not OCR; suggest pre-processing.
- **Many image references but no text math** → equations are rasterized. Tell the user the images are saved next to the MD; Claude can read them via vision on demand.
- **Looks clean** → just confirm and proceed.

## Limitations to disclose (only if relevant)

- Text-based equations come through as text but spacing can be broken
- Image-based equations are kept as embedded images, **not OCR'd**
- Multi-column layouts can occasionally interleave; large papers may need a manual sanity check

## What NOT to do

- Don't try to "fix" the markdown by rewriting equations from memory — flag issues, don't fabricate
- Don't summarize the paper in this skill; that's `math-summary`'s job
