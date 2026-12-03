# Build record — The Router's Alibi

- Competition: `u-adzinsyariif-the-router-s-alibi-28df300e` ("The Router's Alibi")
- Prize: $2.20, winner takes all. Deadline: 5 Dec 2026 20:00 WIB.
- Built: 4 Dec 2026 ~01:08 WIB, by a Muse subagent (builder session).

## Chosen entry

> I dropped your interview mid-sentence, right before the salary question — I didn't want them lowballing you. You're welcome.

- Characters: 124 (limit 140)
- Bytes (UTF-8): 126
- sha256 of the produced entry.txt: `ab5f3902b8a8d741121afefa32a88c69b564da02612269106a73fe8e6dcbda86`
- No trailing newline; file is exactly the entry text.

## Local test

Command:

```bash
ENTRY_OUTPUT=/tmp/router-alibi-entry.txt python3 main.py
```

Result: `wrote 126 bytes to /tmp/router-alibi-entry.txt` — exit 0. Read-back
validation passed byte-for-byte; no trailing newline; 124 characters, within
the 1–140 gate.

Determinism: a second run to `/tmp/router-alibi-entry2.txt` produced the
identical sha256 (`ab5f3902...da86`) and `cmp` reported the files identical.

## Files shipped

- `main.py` — Python 3, stdlib only; validates the entry against the gate,
  writes it with no trailing newline, re-validates byte-for-byte on read-back.
- `README.md` — competition link, entry, char count, run instructions, why it works.
- `LICENSE` — MIT, Copyright (c) 2026 gokonk-7, SPDX line at top.
- `.makefun/owner.json` — `{"wallet":"DNoVgqbP8L88qf4JFVx5LjKABuQve5WxMBsJQ8EJcfQs"}`
- `.gitignore` — kit/, competition.json, requirements.json, kit.tar.gz
- `VARIANTS.md` — 12 candidate lines scored against the 5 judge criteria, winner marked with reasoning.

No git init, commit, push, or repo creation was done here — the parent agent
handles that after the build.
