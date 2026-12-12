# TMBSPACESHIPS archive and claim ledger

Working files for investigating claims made by the X account @TMBSPACESHIPS.

- `data/tweets.json`: 1,522 posts recovered from the Internet Archive capture
  <https://archive.org/details/tmbspaceships> (Nov 2022 to 27 Feb 2026; the capture lists 1,645).
  Parsed from the item's OCR text (`tmbspaceships_djvu.txt`), so wording may contain OCR errors.
  Fields: `i` post number, `d` date (ISO), `r` replying-to, `a` original author if a repost, `t` text.
- `scripts/parse_ocr.py`: OCR text to JSON.
- `data/media/`: 534 photos (WebP) extracted from the archive PDF (`tmbspaceships.pdf`), which embeds the original images.
- `data/media.json`: post number to photo filenames (485 posts have photos).
- `data/claims.json`: snapshot of the claim ledger (verdicts, notes, sources). The live copy is in the artifact database.
- `scripts/map_images.py`: extracts embedded photos from the PDF and assigns each to the post it appears under (header order matches `tweets.json` exactly).
- `scripts/build_media.py`: renumbers and re-encodes those photos into `data/media/`.
- `site/index.html`: the claim-ledger page (published as a claude.ai artifact; claims live in its database).
