# TrumSpire — DM reference

**Spoilers. Players, stop here.**

Open `docs/index.html` in a browser. It works offline, has search, and links entries to each other.

Session 2 drafts that are not in the doc yet live in `src/drafts.py`.

Stat blocks: `src/statblocks.py` (which creature appears where) and `src/srd-monsters.md`.

Rebuild after changing `src/doc.html` (an HTML export of the campaign doc):

    pip install beautifulsoup4
    python3 src/build.py

