# PROJECT CONTEXT — SHSHAZ22 Documentation

> **Purpose of this file:** hand-off/briefing to continue the project in a *new conversation*.
> Upload or paste this at the start of a new chat so the assistant has full context.
> It lives in the project **root** (next to `README.md`), **not** in `content/` (so it isn't published as a doc). A fresh `git archive` zip of the repo already contains it.

---

## 1. What the project is

We are documenting **`SHSHAZ22`** — an IBM-mainframe **COBOL** program (~17,850 lines) that computes the **Israeli individual income-tax assessment for tax year 2022**. It runs online under **CICS**, reads its data from **ADABAS**, and is called as a sub-program via a single `DFHCOMMAREA`.

**Audience:** developers who must **maintain and change** this legacy program but generally **don't know COBOL**. The documentation is in **Hebrew** (the assistant works in English with the user; docs are authored in Hebrew).

**Goal:** a layered, searchable, self-maintaining documentation website so a newcomer can orient, understand any subsystem, look up any routine/field/code/table, and know what's risky to change.

## 2. Source materials (and one caveat)

- `SHSHAZ22-Karin.TXT` — the COBOL source (the program). Fixed-format columns.
- Form **1301 (2022)** PDF — official meaning of input field codes.
- `1301_codes.xlsx` — the output-code (`kodNNN`) dictionary (Hebrew captions).
- A Hebrew "Procedure Division" table and a background narrative (user-provided).

⚠️ **Encoding caveat:** the inline Hebrew comments *inside the .TXT* were destroyed by an encoding conversion (every Hebrew char became `�`). The **code itself** (paragraph names, variables, logic) is fully intact. Business meaning is reconstructed from the sources above + tracing field usage, **not** from the dead inline comments.

## 3. Documentation METHOD (how we write — important)

- **Purpose/story first**, then the actual COBOL, then a plain syntax explanation — always anchored as `PARAGRAPH · line N` so a reader can jump to the source.
- Establish **intent by tracing downstream use**, not just where a field is set.
- Decoding keys used everywhere: **`B…` = registered spouse, `I…` = other spouse**; **input 1301 codes ≠ output `kodNNN` codes** (two separate code spaces).
- English is used with the user; **documents are Hebrew** with domain terms.
- Accuracy over ambition: never fabricate numbers/behavior; flag uncertainty honestly (e.g. we traced a *single-filer* worked example fully but described the couple comparison mechanically because §66 nuances couldn't be verified bit-for-bit).

## 4. Key technical facts about the program (so they needn't be re-derived)

- **Central concept:** the calculation is organized around **calculation type** `IN-HISHUV`/`HISHUV` (1=individual, 2=joint/מאוחד, 3=foreign-resident, 6/7/8=family-company variants, 9→1). For a couple with two incomes the program computes **separate AND joint and keeps the cheaper** (the comparison is at **line 11595**: `IF BMAS NOT < SAVING-MASNIF` → keep separate; ties favor separate; forced-joint 2/7 skips the compare).
- **Pipeline / execution order:** Data loading → Capital gains → Preparation → dispatch to engine(s) → (compare) → Finalisation. **Physical order ≠ execution order** (e.g. `HACHANOT-HISHUV` lives at L14043 but runs from L4558).
- **Paragraph counts (verified):** **906 labels** total = **446** logic paragraphs + **387** `Rnnn`/`Cnnn` field handlers (reached by a computed `GO TO`) + **73** `EX-…` exit labels. (Earlier docs said "358" = standalone logic paragraphs; this was reconciled to ~900.)
- **Everything is global** (no scope); work vars (`AVODA-GV`, `EZ-…`) are reused everywhere — the #1 maintenance hazard.
- **Key anchors:** `TEINAT-SADE` (loader, 2705), `AZMAI-GV` (gains, 4155), `HACHANOT-HISHUV` (prep, 14043), `HISHYAHID-SHAHAR` (individual engine, 4718), `HISHNIF-SHAHAR` (separate, 7006), `HISHMESH-SHAHAR` (joint, 9660), `HUZHISH` (foreign, 11614), `HACOL` (finalise, 12070), `KTIVA` (output + return, 12191). `LINK-SHNSHUMA` (17722) is **dead** — all four calls are commented out. Output ledger via `HACH-LHD` (4123, performed 189×). Tax engine `MASROUT` (13640); capital-gains tax `MISUI-HON` (13756).
- **Real 2022 values in the code:** credit point = **223.00/month (2,676/yr)**; national-insurance deductible **52%** (`AHUZLEUMI`); surtax ceiling **663,240** (`TIKRAT-YESEF`, 3% above); brackets confirm 31%→247,440, 35%→514,920, 47%→663,240, 50% above; kibbutz top 47%; company/חמי״ז rate 23% (`HEVMAS`). Capital-gains rates: 10% inflationary, 20/25% real, 30/25% "shinuy", 15/20/35% foreign. Spread years hardcoded to **2019/2020/2021** tables.

## 5. What has been built (64 documents + framework)

A Hebrew static-site documentation set, grouped (menu order is fixed by `groupOrder` in `config.json`):
- **התחלה** — Start-here reading guide (`05`).
- **רמה 1** — Overview / map (`10`).
- **יסודות** — COBOL primer for modern devs (`15`), worked numeric trace (`16`), Mermaid diagrams (`17`).
- **רמה 2** — six subsystem chapters: data-loading (`21`), capital-gains (`22`), preparation (`23`), individual-engine (`24`), separate-joint-engines (`25`), foreign-finalisation (`26`).
- **רמה 3** — call-graph (`70`), paragraph-index (`71`), field-index/impact (`72`), change-safety guide (`73`), data-structure dictionary (`74`), coverage (`75`), findings (`76`, hand-written: 18 suspected bugs / design questions / dead code / traps / hard-coded values, each re-checked against the source and with a test case to verify). The 70/71/72/75 (and 92) are **auto-generated** by `tools/analyze.py` (75 also reads the רמה 4 location boxes — rerun after editing one, then `build.py`).
- **רמה 4 — פסקאות** — deep per-routine pages: 81x loading — `KLIT-I1` entry/header/ages (`811`), `TEINAT-SADE` loop + routing tables (`812`), the `Rnnn` handler family (`813`), `TEINA-CHUL` + `Cnnn` family (`814`), `SOF-TEINA` + `NETUNEY-MAKOR-LHD` (`815`); 82x capital gains — `AZMAI-GV` stage manager (`820`), `KLITAT-REVAHON` (`821`), `MISUI-HON` (`822`), loss aggregation/offset `RIKUZ`/`KIZUZ-HEFSEDIM-HON` (`823`), `REVAH-AFT-KIZUZH` + `DIRAT-MEGORIM` (`824`), the weighted-average exemption trio `B/I/MAHUZ-MEMUZA` (`825`), spreading `KLITAT-PRISA`…`SOF-HISHUV-BENAIM` (`826`); 83x preparation — `SIKUMHACH-SHAHAR` + `RIKUZREVAHON` (`830`), `SIKUM-REVAHON` (`831`), `EZ-RIKUZHON` (`832`), `HACHANOT-HISHUV` → `HISH-OVDAN-KOSHER` (`833`), `HISH-KERENH` + `HAF-KEREN-HISH` (`834`), `HEM-HACHANOT` (`835`), the three route preparations (`836`), the asset-transfer routines incl. `SIDUR-`/`HAFACHA-SIMUN-REVHON` (`837`), `HISHUV-PTORIM` (`838`); 84x engines (part 1, individual engine) — `EX-SIKUMHACH` routing (`840`), `HISHYAHID-SHAHAR` + deductions (`841`), `BEF-B-SHA` layers (`842`), `MASROUT` (`843`), the `ZIK…` credit family (`844`), `HISHUV-HANACHA` + `HAN-GIL60…` (`845`), `MATAN-KNASOT` → `HAFHET` → `SIKBAS-SHA` (`846`); 84x part 2 — the separate engine `HISHNIF-SHAHAR` (`847`), the joint engine `HISHMESH-SHAHAR` (`848`), the separate/joint comparison (`849`) — documented as differences from the individual engine; 85x finalisation — `HUZHISH` (`850`), `HISHUV-ZIKCHUL` foreign-tax credit (`851`), `HACOL` (`852`), `KTIVA` + `SHTILAT-ISKOT-HON` + the dead `LINK-SHNSHUMA` (`853`); 86x utilities part 1 — `GEMYAHID`/`GEMNIFW` (`862`), `CHISHUV-ZIK-BGEMEL` (`863`), `CHISHUV-ZIK-BTOAR` (`864`), `HISHUV-NEK-YELED-…-2012` (`865`); part 2 — `BHORADAT-NIK` + `HORADA-REVHON-…` (`866`), `HACH-LHD-RECHUSH` / `HACH-LHD-CHUL` (`867`), the summing family (`868`); 86x — `HACH-LHD` (`861`).
- **נספחים** — Appendix A input-code dictionary (`90`), Appendix B output-code dictionary (`91`), and output codes from the code (`92`, auto-generated: every code written to `KHD`, where, and the `SHD` amount beside it; also checks the hand-written `SW-TAB + n` table in 91 and prints `! 91:` warnings).

### רמה 4 — the routine pages
- **Quality bar** (the approved `MISUI-HON` style): purpose first in plain words → where it sits in the big picture (with a Mermaid diagram) → what goes in / comes out → the code explained as prose, anchored `PARAGRAPH · line N` → "what breaks if you change it" → links.
- **Numbering by subsystem** (matches the רמה 2 chapters), `group: רמה 4 — פסקאות`, subtitle `level: רמה 4 · פסקה · <subsystem>`:

  | Band | Subsystem |
  |---|---|
  | 81x | טעינה (loading) |
  | 82x | רווחי הון (capital gains) |
  | 83x | הכנות (preparation) |
  | 84x | מנועי החישוב (engines) |
  | 85x | סיום (finalisation) |
  | 86x | שירות משותף (shared utilities) |

  Ten slots per band; a band that outgrows it can be split into its own menu group later.

## 6. The framework & workflow (how the site is produced)

Project layout: `content/` (Markdown source — the source of truth), `assets/` (`style.css`, `app.js`, bundled `mermaid.min.js`), `site/` (generated output — committed, don't hand-edit), `tools/analyze.py`, `config.json`, `build.py`, `requirements.txt`, `source/SHSHAZ22-Karin.TXT` (the COBOL source, committed), `make_skeleton.py` (makes an empty framework copy for another program).

- **Add/refresh a page:** drop a `.md` in `content/`, run `python build.py`. No manifest to edit.
- **Ordering/placement is auto-discovered** from a numeric filename prefix (e.g. `24-…`) and small front-matter at the top of each file:
  ```
  ---
  title: …
  level: …
  group: …   (e.g. התחלה / רמה 1 / יסודות / רמה 2 / רמה 3 / רמה 4 — פסקאות / נספחים)
  order: 24  (optional; overrides filename number)
  ---
  ```
  Group order comes from `groupOrder` in `config.json` (unlisted groups go after); inside a group, by `order`.
- **Links inside the .md files (for VS Code readers)** — every `python build.py` also:
  - turns cross-references into real Markdown links: `חלק N` → `[חלק N](2N-….md)`, `חלק N §M` / `חלק N, §M` → link to the heading numbered `M.` in that chapter, `נספח א׳/ב׳` → the appendices, and the document-name phrases in `config.json` → `linkAliases` (longest phrase wins). Hebrew prefixes (`בחלק 2`, `לנספח א׳`) are handled. Code, headings, fenced blocks (incl. Mermaid) and existing links are never touched. A page never links to itself (except `§M` → in-page anchor);
  - rewrites the previous / contents / next block at the end of every .md, between `<!-- nav:start -->` and `<!-- nav:end -->` (hidden in the HTML, which has its own pager);
  - rewrites the contents list at the top of `README.md`, between `<!-- contents:start -->` and `<!-- contents:end -->`.
  The build is idempotent: a second run changes nothing. **So: when writing a new page, just write "חלק 2" / "נספח א׳" in plain text and let the build link it.**
- **Heading anchors** follow github-slugger (what VS Code and GitHub use), and the HTML uses the same ids, so one `file.md#anchor` link works in VS Code and on the site (the build rewrites `xx.md` → `slug.html`).
- **Regenerate the reference (L3 70/71/72) from source:** `python tools/analyze.py` then `python build.py` (the build puts the links and nav back into the regenerated files). The analyzer output is deterministic.
- **Framework features:** grouped nav, full-text search (`site/search-index.json`, needs the site *served*, not `file://`), dark theme (localStorage), print CSS, cross-doc links, code line-number captions (a `` `📄 … שורה N` `` line before a code block), Mermaid (write ` ```mermaid ` blocks; **quote multi-word edge labels** or Mermaid 8 errors), a JS fix so the מסמכים panel keeps its scroll position across pages, and removal of stale `site/*.html` pages whose .md was renamed/removed.
- **Deps:** `pip install -r requirements.txt` (`mistune`, `beautifulsoup4`). Needs Python 3.12+ (build.py uses nested f-string quotes).

## 7. Delivery workflow between assistant and user (git + zips)

The project is a git repository: `C:\code\cobol_framework` → `https://github.com/zidonb/cobol_framework` (keep it private), branch `main`.

1. **Start:** the user attaches the current project as a zip made with git archive (committed files only):
   `git archive --format=zip --output="..\cobol_framework_<date>.zip" HEAD`. The assistant unpacks it and works on that copy.
2. **Plan first:** before changing anything, the assistant gives a short plain-English plan. No changes until the user agrees.
3. **Check before handing over:** `python build.py` (twice — the second run must change nothing), VS Code link validation of all .md links (files + heading anchors), a check that every HTML link/anchor resolves, a look at the rendered pages, and a read-through of new text. For analyzer changes: run it twice, outputs identical.
4. **Deliver a zip of ONLY the changed or new source files** (not `site/` — the user rebuilds it), paths from the project root, named `<topic>_<YYYY-MM-DD>.zip`; keep line endings (all text files are LF; `source/*.TXT` is CRLF and untouched) and encoding (UTF-8, no BOM). A deleted file can't travel in a zip: say so and name the file.
5. **With each zip:** the PowerShell unpack command (from the project root:
   `cd C:\code\cobol_framework` then `Expand-Archive -Path .\<name>.zip -DestinationPath . -Force; Remove-Item .\<name>.zip`), then `python build.py`, what to check, and a commit message (title, short list, ending with the Co-Authored-By / Claude-Session lines). **No git commands** (`add`/`commit`/`push`) — the user runs those.
6. The user unpacks, checks, commits (and pushes). Each zip builds on the previous one, so each is committed before the next. Problems → a fixing zip.
7. **Document as we go:** decisions and their reasons go into this file (§10), in the same zips.
8. **Backward sweep after every step:** search all earlier pages (overview, primer, worked trace, diagrams, chapters, 73/74, appendices) for claims the new findings affect; fix them in the same zip; add every serious new risk to the change guide (73) with a link to the routine page; list each fix in the hand-over summary. Automated helpers used so far: VS Code link check, code-name check (every backticked `NAME-WITH-HYPHEN` must exist in the source), caption check (each `📄 … שורה N` must be near its code), Appendix A vs routing tables.

## 8. Current status & next steps

**Status:** the core set is complete and consistent (62 docs, links work in VS Code and HTML).

**Plan — finishing the documentation, in steps (agreed 2026-11-30):**
- **Step 0 (done, 2026-11-30):** links in the .md files, menu order, deterministic analyzer, this file updated.
- **Step 1 — 81x loading (done, 2026-11-30):** pages 811–815; chapter 21 links to them; Appendix B corrected on `NETUNEY-MAKOR-LHD`.
- **Step 2 — 82x capital gains (done, 2026-11-30):** pages 820, 823–826; 821 corrected (type 62 is not excluded from loss offset); chapter 22 corrected (same, and `M` = all appendices, not "the shared part") and linked.
- **Sweep of 81x/82x (done, 2026-11-30):** Appendix A was missing all 67 `COD-TAV1` codes (added); `R009` does not feed spreading; primer/chapter 21 on `CBABEND` (batch only) and handler sizes; overview map rows; worked trace (appendix table arrives pre-filled); 74 (`IN-TAR-LEDA-G/I` = man/woman; code tables); diagram 17; chapter 24 named a non-existent paragraph `MATAN-HANACHA` (real: `HISHUV-HANACHA`); three wrong caption line numbers (22, 24, 25); change guide — loss-offset "order" claim was wrong (buckets are independent), `HACH-LHD` is not the only ledger writer, five new entries.
- **Step 3a — 83x preparation part 1 (done, 2026-11-30):** pages 830–834 + sweep. Sweep fixes: **`analyze.py` read/write bug** (a sentence with several statements counted everything after the first `TO` as written — field index 72 regenerated); **822 had the 20%/25% rule reversed** and described the ownership codes without the renumbering done in preparation; chapter 23 (loss-of-capacity deduction is also for salaried); overview rows; 74 constants; change guide (5 entries).
- **Step 3b — 83x preparation part 2 (done, 2026-11-30):** pages 835–838 + sweep. Sweep fixes: 832 said interest is not in `BTOTINCOME` and called the exemption a disability exemption (both wrong — interest is already in the totals; `EZ-RIKUZHON` subtracts the exempt part; exemptions are low means / age / pension); chapter 23 §5 attribution sentence; chapter 25 unknown-type row (batch stops, otherwise `EXEC CICS RETURN`) and a note that routing reads `EZ-HISHUV`, which preparation may change; overview rows; 74 exemption constants; change guide (3 entries).
- **Step 4a — 84x engines part 1, the individual engine (done, 2026-11-30):** pages 840–846 + sweep. Sweep fixes: **Appendix B computed codes were wrong** — `SW-TAB` is 600/700, not 0, and the meanings of 18–66 had been copied from the input dictionary (now read from the code); chapter 24 (`MASROUT` table starts at 31% and the relief is how earned income gets 10/14/20; credits are computed early but subtracted in `HAFHET`; kibbutz = flat 47%; NI deduction capped by non-work income; "R&D" → scientific-research funding); worked trace 16 (two-step bracket mechanism); chapter 25 and diagram 17 routing (`NEMANUT`, `SW-IKIBUZ`, unknown type); diagram 17 inner sequence and loss-offset order (buckets are independent); chapter 26 `NEMANUT` = digits 2–5 of the file number; 74 (`TABMAS22` had a non-existent 50% bracket; `TAVLATEZER`; constants; `SW-TAB`); 05 (new section on רמה 4 pages); 10 rows; 73 (`MASROUT` rewritten, `HAN-GIL60` rewritten, 6 new entries).
- **Step 4b — 84x engines part 2 (done, 2026-11-30):** pages 847–849 + sweep. Sweep: chapter 25 (joint relief is one for the couple, not "protects each spouse"; 38(ב); RESHUMA restore; comparison before the foreign credit; kibbutz wording); 17 comparison diagram; 10 rows; 73 (`GEMYAHID`, comparison entry, two new engine entries); 831 double-count question answered for `BNOWORK` and the pension exemption; 840 (`FWIFE` vs `ITOTINCOME` criteria); 842 (individual engine does not filter appendices by owner); 91 (spouse fixed codes).
- **Step 5 — 85x finalisation (done, 2026-11-30):** pages 850–853 + sweep. Sweep: **`LINK-SHNSHUMA` was described as running** in 10, 16, 25, 26 (a whole section) and 73 — corrected everywhere (all calls commented out); 26 also links to the new pages and has a fixed caption (17722 → 17782); 846 (the foreign engine runs its second half); 840 link; 73 four new entries and `HACOL` rewritten.
- **Overview refresh (done, 2026-11-30):** 10 opening (results leave only via `DFHCOMMAREA`; exact separate/joint rule), §1 documentation-structure table brought up to date, new section "מה כדאי לדעת לפני שקוראים את הקוד" (six points), `HISHUV` table (9 is not unused; output values 0/4/5/9), §7 routines, §10 reading order; 05 opening; 74 `HISHUV`; new finding on `HISHUV` 9 added to 852 and 73.
- **Step 6a — 86x utilities part 1 (done, 2026-11-30):** pages 862–865 + sweep (links from 24, 26, 841, 844, 847; 73 three new entries and `GEMYAHID` expanded; 91 code 881).
- **Step 6b — 86x utilities part 2 (done, 2026-11-30):** pages 866–868 + sweep: chapter 24 `MISUI-HON` code sample was wrong (taxes `REALI-…-HMNIK`, the after-deduction amount, not `REVAH-…`; the 25% rule for substantial shareholders); `KOD-24 = 1` meaning (fixed 20%, "protected") added to 842 and 73; links from 835, 842, 843, 846; 73 two new entries.
- **Step 7 — coverage page (done, 2026-11-30):** `analyze.py` now also emits `75-coverage.md`. A paragraph is covered if a רמה 4 page's 📍 box names it (home = page whose title names it, else the box that names it earliest) or its first line is inside a range the box declares; `EX-…` otherwise = exit label. Result: 906 labels — 196 named, 678 in a page's range, 32 exit labels, **0 uncovered**. Small box edits in 815, 851, 862, 866, 867, 868 to make ownership explicit. Found one duplicate paragraph name (`NIKMATARAI`, 7066 and 9833; never referenced).
- **Step 8 — findings page (done, 2026-11-30):** `76-findings.md` collects findings מ1–מ18 by severity, with open questions for the program owners. Detail pages carry "רשום גם ב־[ממצאים](76-findings.md) (מN)" next to each finding. New while re-checking: the `TAVLATEZER` comments number rows by `MSREVn`, which holds annex n+1 (מ17); `ODEF180` is dead (מ12); the join/split conditions in the joint engine differ (מ4).
- **Step 9 — output codes from code (done, 2026-11-30):** `analyze.py` `emit_output_codes` writes `92-output-codes-from-code.md`. 272 codes written directly (literal / `SW-TAB`+n / tax layer) + echoed input codes (189 `R`, 63 `C`); ~146 have no meaning in the official dictionary (finding מ19). The check corrected 91: `HUZHISH` does write the 6xx codes (via `GO TO NEXT-HISHHUZ`), and 719/720/750/751 are never written (those four incomes have no spouse field). `build.py` now links "נספח X׳" only to the doc whose `level` is exactly "נספח X׳" (before, letters went by position in the group, so 92 would have turned the tax-form "נספח ג׳" into a link).
- **Step 10 — offline / run instructions (done, 2026-12-01):** the user works air-gapped. The site loads nothing external (Mermaid local, system fonts, no external links). Search used `fetch(search-index.json)`, which fails on `file://`; `build.py` now writes `site/search-index.js` (`window.SEARCH_INDEX`) and `app.js` loads it with a `<script>` tag on first search, so the whole site works by double-clicking `site/index.html`. README has a "הרצה ובניית האתר" section (requirements, offline pip install with `pip download` / `--no-index --find-links`, run order, viewing, what loads from outside) and lists all five generated pages.
- **The planned documentation is complete.** Optional next: check findings against real runs; fill the missing output-code meanings with the program owners. `GEMYAHID` (pension deduction, also computes `BWORK`/`BNOWORK`), `BHORADAT-NIK`, `HACH-LHD-RECHUSH` / `HACH-LHD-CHUL` are deferred to 86x utilities.
- **Then by subsystem, one zip per subsystem (or part), ~5–8 pages each:** 81x loading → 82x capital gains → 83x preparation → 84x engines → 85x finalisation → 86x shared utilities.
- **Coverage tiers** (446 logic paragraphs is too many for one page each):
  - *Key routines* — a full רמה 4 page (~40–60 total): engines, the separate/joint comparison, `MASROUT`, loading and finalisation steps, shared utilities.
  - *Families of similar routines* — one page per family with a table (mainly the 387 `Rnnn`/`Cnnn` field handlers).
  - *`EX-…` exit labels* — no pages; the paragraph index covers them.
- **A coverage page** generated by `analyze.py`: every paragraph and where it is documented, so "full" is measurable.

Other optional work: fold **Appendix B** generation into `tools/analyze.py` (code + xlsx); more hotspot entries in the change-safety guide.

## 9. Gotchas / decisions worth remembering

- Mermaid diagrams render client-side; multi-word **edge labels must be quoted**; the link step never touches fenced blocks (code, Mermaid).
- The field-index is heuristic (statement parsing, not a compiler AST) — strong leads, not formal guarantees; loop counters/scratch vars are filtered out.
- Reconciled paragraph count to **~900** across overview/primer/finalisation docs.
- The worked-trace uses real 2022 tables but is illustrative; a real program run is authoritative for exact figures.
- **Loading-stage findings (81x, from reading the code, not observed in a run):**
  - Code→handler routing is purely positional: Nth code in `COD-TAV`/`COD-TAV1`/`COD-TAV-CHUL` ↔ Nth label in the `AX`/`AX1`/`AX-CHUL` `GO TO … DEPENDING ON` list. Verified aligned (255/67/63, no duplicates). `COD-TAV` and `COD-TAV1` are both full.
  - Unknown input code outside `BATC`/`INTR`: no abend; 1301 unknown code silently ends 1301 loading; **unknown foreign code falls through `ERCH` into `R100` and loops back into the 1301 loop — apparently an endless loop**. Candidate entry for the change guide (73).
  - Until `SOF-TEINA`, the B/I age fields mean man/woman (`IN-TAR-LEDA-G`/`-I`); `SOF-TEINA` swaps them when the registered taxpayer is a woman.
  - `ERR`/`ERCH`, `R251`/`R252` are unreachable; `BGEMEL`/`IGEMEL` lines in `NETUNEY-MAKOR-LHD` never fire; codes 135/180 are logged twice (as 135/35 and 180/80).
  - `analyze.py` span sizes include commented-out code that follows a label — "long" handlers are mostly old commented handlers.
- **Preparation findings (830–834):**
  - `IN-HANMAKA` 95/68 skips preparation, deductions, capital gains and all engines (straight to `HACOL`); code 151's amount is used as the tax.
  - `MESHUT` means "shared (owner 0)" in `SACH-…-MESHUT` but "registered (owner 2)" in `SACH-DIRAT-MEGORIM-MESHUT`.
  - `SIMUN-RH-TAV` is renumbered in preparation (`SIDUR-SIMUN-REVHON` 2→0; `HAFACHA-SIMUN-REVHON` 0→3, 2→0); `MISUI-HON` sees the new codes.
  - `SIKUM-REVAHON`: some gains go into two accumulators; in the spread branch foreign gains are not accumulated.
  - Loss-of-capacity deduction: 10 sources per spouse (6 self-employed vs code 112/113, 4 salaried vs 206/207), one annual cap 11,079; study fund: 4.5% up to 270,000 minus covered salary (if code 218 missing, all salary counts as covered).
  - Interest-income exemptions (low means, age, pension) are subtracted from `BTOTINCOME`/`ITOTINCOME` only through `HISHUV-PTORIM`, and only if code 243 ≠ 3 (the interest itself is already in the totals).
  - `HEM-HACHANOT` may change `EZ-HISHUV` 2→1 and 7→6 when the spouse has property income — the route the engines take is decided after preparation, not by the input alone.
  - Shared property (owner 0) is attributed to the spouse with the higher earned income; on a tie, to the registered spouse.
  - **Fall-through trap:** `PERFORM HIBUR-RECHUSH-BENZUG THRU EX-HIBUR-BENZUG` also runs `SHTILA-LMESHUTAF` (no `EXIT` between them), whose `MOVE`s overwrite what the `ADD`s just did. Reordering paragraphs changes results.
  - `IPUS-RASHUM` does not zero 13 of the 2xx fields (they are not read afterwards).
  - `MAKOR-154/254/354` appendix counts are added into income sums — they act as a presence marker, not an amount.
  - Interest exemptions reduce the interest fields from the 25% rate down to 10%, higher earner first; `SHMOR-…` keeps the original values.
- **Individual-engine findings (840–846, from reading the code):**
  - Routing order in `EX-SIKUMHACH`: trust (`NEMANUT = 5020`, digits 2–5 of `IN-TIK`, types 1/3) → joint 2/7 → separate (`FWIFE` **or** `SW-IKIBUZ`) → individual → foreign 3/8 → stop (batch) / silent `EXEC CICS RETURN`.
  - `TABMAS22` starts at 31%; brackets 10/14/20 are given to earned income (≤ 178,080) by `HISHUV-HANACHA` as a reduction of `MASTABB1(1)`. Age 60+: `HAN-GIL60…` uses the unused room for other income, highest rate first, as a **credit**.
  - 21 income layers in `TAVLATEZER`: row 1 ordinary, rows 2–15 appendix 14…1, 16–21 capped-rate incomes; `MISUI-HON` adds to the same row (`J` from 15 down). Rows 4–5 (appendices 12, 11) have threshold 502,920 instead of 514,920 — looks stale.
  - Credits: computed into `S-WORK-10` early, subtracted in `HAFHET` rows 1→21; unused credit lost. Tax on interest/dividends/surtax goes into row 18 **before** `HAFHET`; tax on rent/gambling/pension etc. is added to `BMAS` **after** (credits never reduce it). `BTIPUL-053-ZIK` overwrites `BMAS` when code 053 exists.
  - Dead inputs: `BNIKMATARA` (never written), `EZ-BSFAR093` (`R093` commented), `MM-BBACK-WORK` (loader line commented).
  - Deduction, credit, relief and penalty code exists in four copies (individual, separate ×2, joint, foreign); many rates are literals inside formulas.
  - Appendix B: `SW-TAB` = 600 (individual, joint, separate-registered) / 700 (separate-spouse); foreign engine does not write these codes. Layer tax codes 601–607, 630–637, 608–613.
- **Separate/joint findings (847–849, from reading the code):**
  - `RESHUMA` (line 2322 onwards) holds the output **and** most income/deduction fields, the tax results (`HISHUV`, `BMAS`, `IMAS`, `SACHMAS`, `MHBAS`) and the journal (`NIGHD`/`KHD`/`SHD`). Saving/restoring it (`SAVING-LIFHISHNIF`, `SAVING-HISHNIF`) is how the engines reset and how the separate result is brought back. `MAS-SOFI-TAV` is outside and restored separately.
  - Separate = two copies of the individual engine (spouse first, `SW-TAB` 700; then registered, 600); layers are filtered by owner and packed. The individual engine does **not** filter by owner.
  - Joint merges `I…` into `B…` (~60 `ADD`s), computes, un-merges after credits. One earned-income relief and one surtax threshold for the couple. Section 38(ב) (`ZIKM-38B`): small spouse income (≤ 5 × spouse credits) is left out entirely.
  - Comparison uses tax **before** the foreign credit; tie → separate; 137 and kibbutz → separate; joint chosen → `HISHUV` 4 (from 1/9) or 9 (from 6).
  - Path-dependent: `BZIKB-140`/`IZIKB-240` are zeroed after separate and not restored, so the joint after separate ignores codes 140/240, but direct joint (2/7) uses them. Dead: `MHS-KIZUZ-MHS`, `SW-IKIZUZ-MHS`, `BMAS-AFTER-MHS` (never written); `EZ-ISFAR193` (`R193` commented). Merge/un-merge conditions differ (`ITOTINCOME-38B` vs `ITOTINCOME`).
- **Finalisation findings (850–853, from reading the code):**
  - `HUZHISH` copies only the first half of the individual engine (deductions, layers, its own credits — area resident code 148, legal foreign worker code 138) and then `GO TO NEXT-HISHHUZ` (5703): relief, age 60, fines, surtax, `HAFHET`, foreign credit are the individual engine's code. Trust files of type 1 end with `HISHUV` = 5.
  - Foreign-tax credit (`HISHUV-ZIKCHUL`): per source a cap (share of regular tax after credits from `HISHUV-MAS-LCHUL`, or a fixed rate) plus surtax share; excess logged as 5xx (501–524, 565); total 598; code 188 → 588. Gambling and trust credits are taken out before the cap against total tax and put back after.
  - `HACOL`: advance basis = `MHBAS` − withheld (042) + 45% incentive deductions + 3% surtax + COVID-grant reduction + 35% × (279 − 079); couple vs each spouse by `HISHUV` 2/4/7/9; short form 137 zeroes all tax results (the engines still run). `FIL19` is never loaded (`R03` commented).
  - `KTIVA`: three output fields are named for old rates (`COP-REV-REALI-10` ← 20% ERC, `COP-REALI-15-ZR` ← 20% ZAR, `COP-REALI-25-ZR` ← 30%). End: `MAKOR = 'CICS'` → `EXEC CICS RETURN`, else `GOBACK` (the opposite test from `EX-SIKUMHACH`).
  - `LINK-SHNSHUMA` (NATURAL `SHNSHUMA` via `COBTONAT`) is never called; this is why `MHS-KIZUZ-MHS` is always 0.
- **Utilities findings (862–865, from reading the code):**
  - `GEMYAHID` jumps forward (`GO TO GEMYAHID73`) and the computation returns to `GEMYAHIDX` by `GO TO`, inside the `PERFORM … THRU GEMYAHIDSF` range. It builds `BWORK`/`BNOWORK`. `BGEMEL` is never loaded (`R31` commented) and is used as the output deduction. "Beneficiary member" path when deposits ≥ 20,258; if code 233 is neither 0 nor 2 there is **no** deduction at all.
  - `CHISHUV-ZIK-BGEMEL` adds to `FBPENSIA` and `BZIKB` — this is why the joint engine restores `FBPENSIA` (outside `RESHUMA`).
  - `CHISHUV-ZIK-BTOAR`: `AVODA-GV` is not reset at the start; a listed degree code whose year matches no rule adds a stale `AVODA-GV` (possibly `BTOTHMNIK`) to credits — likely bug. The joint engine calls only the registered spouse's version.
  - Child points: shared working fields (`YELADIM-HAZAKA` …) must be filled by the caller; men get points only for children up to 12 (`NIFRD`, `SW-MIN = 1`); shared custody halves.
  - `BHORADAT-NIK` order (10% → 35%) means deductions offset the highest-rate income first; `MISUI-HON` taxes `REALI-…-HMNIK` (what is left after deductions). `KOD-24 = 1` = real gain at a fixed 20% ("protected"). `HACH-LHD-RECHUSH` logs 54 property fields after attribution. `BTIPUL-053-ZIK` recomputes `BMAS` from the pre-`HAFHET` figure.
  - **`HISHUV` 9 has two meanings.** Input 9 is routed like 1 (`KLIT-I1` sets `HISHUV` = 1 but `EZ-HISHUV` stays 9 and `EZ-RIKUZHON` copies it back, line 4559); output 9 also means "joint chosen from 6". `HACOL` treats 9 as joint, so an input-9 case that stays separate gets a couple advance basis. Not known whether input 9 occurs.
  - Before claiming a field is "never read", check with a plain text search — the analyzer is heuristic (it now handles multi-statement sentences).
- **Capital-gains findings (82x, from reading the code):**
  - The appendix table `TAVLAT-ISKOT-HON` and record `KOVEZ-NIS-REVHON-113` are part of `DFHCOMMAREA` — the caller sends them pre-filled; `BNISPACHIM` (code 054) is not checked against `OCCURS 14`.
  - `HIPUS-HACH-LOKAVIL` still runs but its switches are no longer read (the only reader is commented out).
  - Loss offset is per appendix and per bucket; leftover loss is dropped; action code 75 counts ×3.5.
  - `REVAH-KOLEL-TAV` is only ever raised, never lowered; `SACH-DIRAT-MEGORIM-MESHUT` holds owner 2 (registered), and shared (0) residential appendices are not summed.
  - Spreading: brackets are loaded only for years 1–3 (2021/2020/2019); years 4–5 would reuse 2019 brackets with 2018/2017 rates; `SM-PRISA` keeps only the last 4 digits of `TARICH-NIG-RH`. Annual update = 3 places (rate rows, bracket table, the `IF J = …` lines).

## 10. Decisions (and why)

| Date | Decision | Why |
|---|---|---|
| 2026-11-30 | Links are written **into the .md files** by `build.py` (not only into the HTML). | Some users read the raw .md in VS Code; links existed only in the generated HTML. Generating them keeps them correct as pages are added. |
| 2026-11-30 | Cross-references are detected automatically (`חלק N`, `§M`, `נספח X`, `linkAliases`) instead of hand-written links. | Authors keep writing plain Hebrew references; one rule set covers old pages, new pages and the regenerated 70/71/72. |
| 2026-11-30 | Heading anchors use github-slugger rules in both the .md links and the HTML ids. | Readers use VS Code, which uses those rules; matching ids lets one link work in both places. |
| 2026-11-30 | Previous/next in the .md is a generated, marked block; hidden in the HTML. | It must follow the page order automatically; the site already has its own pager. |
| 2026-11-30 | Menu/group order is set by `groupOrder` in `config.json`. | `רמה 4` (821…) sorted after `נספחים` (90/91) by number; appendices belong last. |
| 2026-11-30 | `analyze.py` breaks ties by name; build/analyze write LF on every OS. | Same input must give byte-identical output, so git diffs show only real changes. |
| 2026-11-30 | `site/` is committed. | Colleagues get the HTML straight from the repository. |
| 2026-11-30 | The build deletes `site/*.html` pages that no longer have a .md. | Old renamed pages (`routine-*.html`) were left behind. |
| 2026-11-30 | Work moves to git + zips of changed files (§7). | Every change is reviewed and committed step by step. |
| 2026-11-30 | Handler families get one page that explains the patterns, with counts and the special cases; the per-code table stays in Appendix A and is linked, not repeated. | 324 near-identical handlers don't deserve 324 pages; one source of truth for code→handler. |
| 2026-11-30 | Zips carry source files only (no `site/`); the user runs `python build.py` after unpacking and commits the rebuilt `site/` too. No git commands in hand-over notes — only unpack command, checks and a commit message. | `site/` is generated; shipping it made every zip large. The user asked for this. |
| 2026-11-30 | A backward sweep runs after every step (§7 item 8). | Findings in later routines often correct statements in earlier pages; without a sweep the set drifts out of sync. |
| 2026-11-30 | Findings that come only from reading the code (not from a run) are written as such on the page. | Accuracy over ambition: e.g. the foreign-code loop in 814 must be verified before anyone relies on it. |

---

*End of context. A new conversation can start from here: attach a fresh `git archive` zip of the repository and follow §7.*
