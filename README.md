# OCR AS Ancient History (H007) revision site

Built the same way as the other Stanley Studying Section sites: everything in `site/` is generated – never edit it by hand.

## Rebuild

```
python tools/fetch_ocr.py                  # H007/01 and /02 (June 2022 – June 2025) and H407/11, /21 (Nov 2021 – June 2025): papers, mark schemes, reports
python tools/past.py --crops --pdfdata     # split every paper into questions; crops + print data (always pass both flags)
python build.py                            # whole site (add --no-pdf for a fast HTML-only build)
```

Preview: the `ocranc-site` launch configuration in `.claude/launch.json` (port 8816). localStorage prefix `ocranc:`.

## What is where

- `bank/conf.py` – everything site-specific the shared generator reads: file pattern, paper checks, topic rules (keywords plus date-range rules
  for the Greek period), mock layout. H407 papers keep only Section A (the period study shared with the AS).
- `bank/topics.py` – 14 topics: six for the Greek period study, eight for the Roman (including themes across the dynasty and the sources).
- `bank/anc.py` – OCR-style five-level grids and constructors; `bank/q_greek.py`, `q_roman.py`, `q_extra.py`, `q_sources2.py` – 158 practice
  questions. Passages are paraphrases of ancient writers, written for this site and labelled with book and chapter.
- `bank/notes_anc.py` with `bank/notekit.py` – notes, key dates and sources per topic; quick checks generated from the key dates.

OCR removes copyrighted modern passages from its public papers; those gaps are OCR's.

## Old-specification papers

The legacy kit is in place but has no sources: OCR no longer lists the old Classics: Ancient History papers (F391–F394), and the copies left
online are single specimen files with no index.

Real OCR papers, mark schemes and reports are © OCR and linked for private revision; everything else is original.

## A* deep dives

`deep/*.py` holds the A* deep dives: step-by-step breakdowns, SVG diagrams, step-through animations, full-marks model answers
and self-tests (the block types are listed at the top of `tools/deepdive.py`; `deep/_svg.py` has the drawing helpers).
`python tools/deepdive.py` injects them into the built notes and topic pages and adds `site/deep.css` and `site/deep.js`;
`build.py` runs it at the end, and running it again replaces what it added.
