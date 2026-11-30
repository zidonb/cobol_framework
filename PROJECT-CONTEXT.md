# PROJECT CONTEXT — SHSHAZ22 Documentation

> **Purpose of this file:** hand-off/briefing to continue the project in a *new conversation*.
> Upload or paste this at the start of a new chat so the assistant has full context.
> Keep it in the project **root** (next to `README.md`), **not** in `content/` (so it isn't published as a doc).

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
- **Key anchors:** `TEINAT-SADE` (loader, 2705), `AZMAI-GV` (gains, 4155), `HACHANOT-HISHUV` (prep, 14043), `HISHYAHID-SHAHAR` (individual engine, 4718), `HISHNIF-SHAHAR` (separate, 7006), `HISHMESH-SHAHAR` (joint, 9660), `HUZHISH` (foreign, 11614), `HACOL` (finalise, 12070), `LINK-SHNSHUMA` (assessment link, 17722). Output ledger via `HACH-LHD` (4123, performed 189×). Tax engine `MASROUT` (13640); capital-gains tax `MISUI-HON` (13756).
- **Real 2022 values in the code:** credit point = **223.00/month (2,676/yr)**; national-insurance deductible **52%** (`AHUZLEUMI`); surtax ceiling **663,240** (`TIKRAT-YESEF`, 3% above); brackets confirm 31%→247,440, 35%→514,920, 47%→663,240, 50% above; kibbutz top 47%; company/חמי״ז rate 23% (`HEVMAS`). Capital-gains rates: 10% inflationary, 20/25% real, 30/25% "shinuy", 15/20/35% foreign. Spread years hardcoded to **2019/2020/2021** tables.

## 5. What has been built (18 documents + framework)

A Hebrew static-site documentation set, grouped:
- **התחלה** — Start-here reading guide (`05`).
- **רמה 1** — Overview / map (`10`).
- **יסודות** — COBOL primer for modern devs (`15`), worked numeric trace (`16`), Mermaid diagrams (`17`).
- **רמה 2** — six subsystem chapters: data-loading (`21`), capital-gains (`22`), preparation (`23`), individual-engine (`24`), separate-joint-engines (`25`), foreign-finalisation (`26`).
- **רמה 3** — call-graph (`70`), paragraph-index (`71`), field-index/impact (`72`), change-safety guide (`73`), data-structure dictionary (`74`). The 70/71/72 are **auto-generated** by `tools/analyze.py`.
- **נספחים** — Appendix A input-code dictionary (`90`), Appendix B output-code dictionary (`91`).

## 6. The framework & workflow (how the site is produced)

Project layout: `content/` (Markdown source — the source of truth), `assets/` (`style.css`, `app.js`, bundled `mermaid.min.js`), `site/` (generated output — don't hand-edit), `tools/analyze.py`, `config.json`, `build.py`, `requirements.txt`, `source/` (place `SHSHAZ22-Karin.TXT` here to run the analyzer).

- **Add/refresh a page:** drop a `.md` in `content/`, run `python build.py`. No manifest to edit.
- **Ordering/placement is auto-discovered** from a numeric filename prefix (e.g. `24-…`) and small front-matter at the top of each file:
  ```
  ---
  title: …
  level: …
  group: …   (e.g. התחלה / רמה 1 / יסודות / רמה 2 / רמה 3 / נספחים)
  order: 24  (optional; overrides filename number)
  ---
  ```
- **Regenerate the reference (L3 70/71/72) from source:** `python tools/analyze.py path/to/SHSHAZ22-Karin.TXT` then `python build.py`.
- **Framework features:** grouped nav, full-text search (`site/search-index.json`, needs the site *served*, not `file://`), dark theme (localStorage), print CSS, auto cross-doc links (`חלק N`, `נספח א׳`), code line-number captions (a `` `📄 … שורה N` `` line before a code block), Mermaid (write ` ```mermaid ` blocks; **quote multi-word edge labels** or Mermaid 8 errors; the build must **not** linkify inside mermaid — already handled), and a JS fix so the מסמכים panel keeps its scroll position across pages.
- **Deps:** `pip install -r requirements.txt` (`mistune`, `beautifulsoup4`). Needs Python.

## 7. Delivery workflow between assistant and user

- **Steady state:** the assistant sends **individual `.md` files**; the user drops them in `content/` and runs `python build.py`. (Do NOT send a full zip for routine content.)
- **Full zip only for infrastructure changes** (new tool, new asset like Mermaid, or a consolidation). Latest full build is **`shshaz22-docs-v4-final.zip`** (plus later single-file fixes to `app.js` for the panel scroll).
- To view: the user can share just the **`site/`** folder (search needs it served).

## 8. Current status & possible next steps

**Status: the core is complete.** All subsystems, reference layers, and code dictionaries exist; the set is internally consistent (cross-refs resolve, unique ordering).

Optional future work (none are gaps, just depth/polish):
- Fold **Appendix B** generation into `tools/analyze.py` (uses code + xlsx) so output codes auto-refresh.
- More **hotspot deep entries** in the change-safety guide (~15 done; ~15–20 more possible; diminishing returns).
- Occasional consistency re-reads after new code changes.

## 9. Gotchas / decisions worth remembering

- Mermaid diagrams render client-side; multi-word **edge labels must be quoted**; the build strips linkify from mermaid blocks.
- The field-index is heuristic (statement parsing, not a compiler AST) — strong leads, not formal guarantees; loop counters/scratch vars are filtered out.
- Reconciled paragraph count to **~900** across overview/primer/finalisation docs.
- The worked-trace uses real 2022 tables but is illustrative; a real program run is authoritative for exact figures.

---

*End of context. A new conversation can start from here and continue sending `.md` files for the user to drop into `content/`.*
