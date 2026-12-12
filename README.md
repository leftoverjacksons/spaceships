# TMBSPACESHIPS archive and claim ledger

Working files for investigating claims made by the X account @TMBSPACESHIPS.

- `data/tweets.json`: 1,522 posts recovered from the Internet Archive capture
  <https://archive.org/details/tmbspaceships> (Nov 2022 to 27 Feb 2026; the capture lists 1,645).
  Parsed from the item's OCR text (`tmbspaceships_djvu.txt`), so wording may contain OCR errors.
  Fields: `i` post number, `d` date (ISO), `r` replying-to, `a` original author if a repost, `t` text.
- `scripts/parse_ocr.py`: OCR text to JSON.
- `scripts/map_images.py`: maps photos embedded in the archive PDF to their posts.
- `site/index.html`: the claim-ledger page (published as a claude.ai artifact; claims live in its database).
