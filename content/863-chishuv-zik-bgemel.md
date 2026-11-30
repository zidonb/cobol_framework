---
title: CHISHUV-ZIK-BGEMEL / -IGEMEL — זיכוי על הפקדות לקצבה וביטוח
level: רמה 4 · פסקה · שגרות עזר
group: רמה 4 — פסקאות
order: 863
---

# `CHISHUV-ZIK-BGEMEL` / `CHISHUV-ZIK-IGEMEL` — זיכוי על הפקדות לקצבה וביטוח

> **📍 מיקום בקוד**
> `CHISHUV-ZIK-BGEMEL`: שורות **12702–13011** (`BZIKB-NEXT` בשורה 12726). `CHISHUV-ZIK-IGEMEL`: שורות **13013–13311** — אותו קוד לבן/בת הזוג.
> נקראת מ־`HISH-ZIKB` בכל מנוע (5643 ובעותקים), אחרי `PERFORM HEMGEM2`, ומ־`HISH-IZIKB` (7802) לבן/בת הזוג.

## התפקיד — מה היא עושה ולמה

[GEMYAHID](862-gemyahid.md) קבעה כמה מההפקדות **מנוכה** מההכנסה. השגרה הזו מחשבת **זיכוי** (הפחתה מהמס) על שאר ההפקדות והתשלומים:

- **`ZIK-45`** — 35% מהפקדות לקצבה שלא נוכו, 35% מביטוח קצבת שאירים (קוד 140), ו־25% מביטוח חיים (`BZIKB`, קוד 036) — כל אחד עד תקרה משלו. יומן 836.
- **`BZIK-NOSAF`** — תוספת לעצמאי: 35% מחצי אחוז מההכנסה העסקית שלא בוטחה. יומן 887.

שני הסכומים נוספים ל־`S-WORK-10` ב־`HISH-ZIKB` ([844](844-zik-family.md)).

## איפה זה יושב בתמונה הגדולה

```mermaid
graph TD
  Z["HISH-ZIKB · 844"] --> H2["PERFORM HEMGEM2 · בסיסי הכנסה · 862"]
  H2 --> C["CHISHUV-ZIK-BGEMEL"]
  C --> O["ODEF135 · ההפקדה שלא נוכתה · FBPENSIA += …"]
  O --> Q{"SW-BGEM152 · עמית מוטב?"}
  Q -->|"לא"| R["תקרות לפי BHACHMEZ-W / -NW · 7% · 5% · 1.5%"]
  Q -->|"כן"| M["תקרות לפי הכנסה מבוטחת / לא מבוטחת"]
  R --> K["ZIK-45 = 35% / 35% / 25%"]
  M --> K
  K --> N["BZIK-NOSAF · עצמאי בלי ביטוח אובדן כושר"]
  N --> B["BZIKB += FBPENSIA + BZIKB-140 …"]
  B --> S["S-WORK-10 · יומן 836, 887"]
```

## מה נכנס ומה יוצא

- **נכנס:** `SADE3135`, `BGEMEL` / `BGEMEL152`, `EZ-NIKBAAL135` (מ־[862](862-gemyahid.md)); `FBPENSIA` (045), `BAMIT-AZMAI` (268), `BZIKB` (036), `BZIKB-140` / `SADE140` (140), `SADE045`, `SADE036`; `SW-BGEM152`; `BHACHMEZ-W`, `BHACHMEZ-NW`, `BHACHMEVUTACHAT`, `BHACHNOMEVUTACHAT`; `BKOSHER`, `BKOSHER206` (ביטוח אובדן כושר, [833](833-hish-ovdan-kosher.md)); הכנסה עסקית (`BHACHKAVIL` …).
- **יוצא:** `ZIK-45`, `BZIK-NOSAF`, `ODEF135`, `ODEF-HAFKADOT`; **ומשנה שדות קלט:** `FBPENSIA` (מוסיף את ההפקדה העודפת), `BZIKB` (מוסיף את `FBPENSIA`, `BZIKB-140` ו־לפעמים `BAMIT-AZMAI`).

| קבוע | ערך | שורה |
|---|---|---|
| `ZIKBGAG` / `ZIKBGAG-MUTAV` | 2,076 | 1608–1609 — רצפה לתקרה |
| `TIKHACHNOMEV` | 213,600 | 1675 |
| אחוזים בקוד | 7%, 5%, 1.5%, 0.5%; 35%, 25% | 12754–12998 |

## הקוד, מוסבר

**(א) מה לא נוכה.** בהתחלה (12703–12725): `ODEFGMLKIZ` = מה שהופקד פחות מה שנוכה (`SADE3135 − BGEMEL`, או `− BGEMEL152` ב"עמית מוטב"), פחות `EZ-NIKBAAL135`. מה שנשאר מהפקדת קוד 135 (עד הסכום של קוד 135 עצמו) **מתווסף ל־`FBPENSIA`** ונשמר ב־`ODEF135` — כך הוא יקבל זיכוי יחד עם ההפקדות לקצבה. אם אין כלום לזכות (`BZIKB`, `FBPENSIA`, `BAMIT-AZMAI`, `BZIKB-140` כולם 0) — יוצאים עם `ZIK-45 = 0`.

**(ב) התקרות.**

`📄 SHSHAZ22-Karin.TXT · שורה 12753`

```cobol
IF SW-BGEM152 = 0
   COMPUTE TIKTASH-NEW ROUNDED = (BHACHMEZ-W * 0.07) + (BHACHMEZ-NW * 0.05)
   IF TIKTASH-NEW < ZIKBGAG   MOVE 1 TO SW-ZIKBGAG   MOVE ZIKBGAG TO TIKTASH-NEW
ELSE
   COMPUTE TIKTASH-NEW ROUNDED = (BHACHMEVUTACHAT * 0.07) + (BHACHNOMEVUTACHAT * 0.05)
   …
TIKTASH-OLD     = (BHACHMEZ-W * 0.05) + (BHACHMEZ-NW * 0.05)       ← לביטוח חיים
TIKTASH-SHERIM  = (BHACHMEZ-W * 0.015) + (BHACHMEZ-NW * 0.015)     ← לקצבת שאירים
```

**(ג) הזיכוי — מסלול רגיל.**

`📄 SHSHAZ22-Karin.TXT · שורה 12807`

```cobol
COMPUTE FBPENSIA = FBPENSIA + BAMIT-AZMAI.
AVODA-GV1 = min(FBPENSIA, TIKTASH-NEW)                                 ← לקצבה
AVODA-GV2 = min(BZIKB-140, TIKTASH-NEW − AVODA-GV1, TIKTASH-SHERIM)     ← קצבת שאירים
AVODA-GV3 = min(BZIKB, TIKTASH-OLD − AVODA-GV2, TIKTASH-NEW − GV1 − GV2) ← ביטוח חיים
COMPUTE ZIK-45 = AVODA-GV1 * 0.35 + AVODA-GV2 * 0.35 + AVODA-GV3 * 0.25.
```

**(ד) מסלול "עמית מוטב"** (`SW-BGEM152 = 1` ויש הכנסה מבוטחת): אותו רעיון, אבל ההפקדות נמדדות מול תקרה שכיר (`TIKTASH-SACIR`, מקוד 045) ותקרה עצמאי בנפרד, ו־`SADE140` / `SADE036` במקום `BZIKB-140` / `BZIKB`.

**(ה) `BZIK-NOSAF`.** כשאין ביטוח אובדן כושר (`BKOSHER = 0` ו־`BKOSHER206 = 0`), יש הכנסה עסקית, ויש הפקדה עודפת: 0.5% מההכנסה העסקית שלא בוטחה (עד `TIKHACHNOMEV − SADE244`), עד `ODEF-HAFKADOT` — ו־35% מזה.

**(ו) שינוי שדות בסוף.**

`📄 SHSHAZ22-Karin.TXT · שורה 13006`

```cobol
IF (SW-BGEM152 = 1 AND BHACHMEVUTACHAT > 0)
    ADD FBPENSIA BZIKB-140 BAMIT-AZMAI TO BZIKB
ELSE
    ADD FBPENSIA BZIKB-140 TO BZIKB.
```

`FBPENSIA` ו־`BZIKB` יוצאים מהשגרה **שונים** ממה שנכנסו. `BZIKB` נמצא בתוך `RESHUMA` ולכן חוזר לבד לפני המאוחד; `FBPENSIA` מחוץ ל־`RESHUMA`, ולכן המנוע הנפרד מאפס אותו והמאוחד משחזר אותו מ־`E-FBPENSIA` ([847](847-hishnif-shahar.md) (ה), [848](848-hishmesh-shahar.md) (א)). זה ההסבר לשחזור.

## מה יישבר אם תשנו

- **השגרה לא ניתנת להרצה פעמיים על אותם נתונים.** היא מוסיפה ל־`FBPENSIA` ול־`BZIKB`. כל קריאה נוספת חייבת לבוא אחרי שחזור.
- **תלות ב־`HEMGEM2`.** התקרות משתמשות ב־`BHACHMEZ-W` / `-NW` שנבנו ב־`PERFORM HEMGEM2` מיד לפני. סדר הקריאות ב־`HISH-ZIKB` חשוב.
- **השיעורים** (7%, 5%, 1.5%, 35%, 25%, 0.5%) כתובים בתוך הנוסחאות — ובארבעה מקומות (`ZIK-45` כפול שני מסלולים, ושני בני הזוג).
- **`SW-BGEM152`** נקבע ב־[862](862-gemyahid.md). שינוי בתנאי "עמית מוטב" שם משנה את כל החישוב כאן.

## קישורים

[GEMYAHID](862-gemyahid.md) (הניכוי, ו־`SW-BGEM152`) · [ZIK…](844-zik-family.md) (`HISH-ZIKB`, יומן 836 / 887) · [ביטוח אובדן כושר](833-hish-ovdan-kosher.md) · [847](847-hishnif-shahar.md) · [848](848-hishmesh-shahar.md) · [נספח א׳](90-appendix-field-codes.md) (036, 045, 140, 268) · *[מדריך שינוי](73-change-guide.md)*.

<!-- nav:start -->

---

**הקודם:** [GEMYAHID / GEMNIFW — ניכוי גמל ופנסיה](862-gemyahid.md) · [תוכן העניינים](../README.md#תוכן-העניינים) · **הבא:** [CHISHUV-ZIK-BTOAR / -ITOAR — זיכוי על תואר אקדמי](864-chishuv-zik-btoar.md)

<!-- nav:end -->
