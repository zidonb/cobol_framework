---
title: ההשוואה נפרד / מאוחד — איזו שומה נשמרת
level: רמה 4 · פסקה · מנועים
group: רמה 4 — פסקאות
order: 849
---

# ההשוואה נפרד / מאוחד — איזו שומה נשמרת

> **📍 מיקום בקוד**
> סוף `HISHMESH-SHAHAR`, שורות **11584–11609** (אין לקטע תווית משלו). השמירה שההשוואה נשענת עליה נעשית בסוף המנוע הנפרד, שורות 9635–9654 ([847](847-hishnif-shahar.md) (ד)).
> שני היציאות: `GO TO HACOL` (11603 או 11609).

## התפקיד — מה היא עושה ולמה

בני זוג ששניהם בעלי הכנסה מחושבים פעמיים — נפרד ([847](847-hishnif-shahar.md)) ומאוחד ([848](848-hishmesh-shahar.md)). כאן נבחרת השומה שנשארת:

- **המאוחד נשמר** רק אם הוא **זול יותר ממש** מהנפרד, ואין סיבה מיוחדת להשאיר נפרד.
- **אחרת — הנפרד נשמר:** כל רשומת השומה (`RESHUMA`, כולל היומן) מוחזרת למצב שאחרי החישוב הנפרד.

בתיק מאוחד־חובה (סוג 2 או 7) אין השוואה — המאוחד הוא התוצאה.

## איפה זה יושב בתמונה הגדולה

```mermaid
graph TD
  N["847 · נפרד · SAVING-HISHNIF · SAVING-MASNIF = BMAS + IMAS"] --> M["848 · מאוחד · BMAS"]
  M --> F{"EZ-HISHUV = 2 או 7?"}
  F -->|"כן"| H1["HACOL · מאוחד חובה"]
  F -->|"לא"| C{"BMAS ≥ SAVING-MASNIF · או טופס 137 · או קיבוץ?"}
  C -->|"כן"| SEP["SAVING-HISHNIF → RESHUMA · MAS-SOFI-TAV משוחזר"]
  SEP --> H2["HACOL · נפרד"]
  C -->|"לא"| JN["HISHUV = 4 (מ־1/9) או 9 (מ־6)"]
  JN --> H3["HACOL · מאוחד"]
```

## מה נכנס ומה יוצא

- **נכנס:** `BMAS` (מאוחד), `SAVING-MASNIF`, `SAVING-HISHNIF`, `SAVING-MASOFI-RH(I)`, `SAVING-MASOFI-LIFZIK-RH(I)`, `EZ-HISHUV`, `TOFES-MEKUZAR`, `SW-BKIBUZ`, `SW-IKIBUZ`.
- **יוצא:** `RESHUMA` (הנפרדת או המאוחדת); `MAS-SOFI-TAV(I)`, `MAS-SOFI-LIFZIK-TAV(I)`; `HISHUV`.

## הקוד, מוסבר

`📄 SHSHAZ22-Karin.TXT · שורה 11584`

```cobol
IF EZ-HISHUV = (2 OR 7)   GO TO HACOL.
IF (BMAS NOT < SAVING-MASNIF) OR (TOFES-MEKUZAR = 137)
    OR (SW-BKIBUZ > 0) OR (SW-IKIBUZ > 0)
    MOVE SAVING-HISHNIF TO RESHUMA
    PERFORM VARYING I FROM 1 BY 1 UNTIL I > 14
        MOVE SAVING-MASOFI-RH (I)        TO MAS-SOFI-TAV (I)
        MOVE SAVING-MASOFI-LIFZIK-RH (I) TO MAS-SOFI-LIFZIK-TAV (I)
    END-PERFORM
    GO TO HACOL.
IF EZ-HISHUV = (1 OR 9)   MOVE 4 TO HISHUV.
IF EZ-HISHUV =  6         MOVE 9 TO HISHUV.
GO TO HACOL.
```

**(א) מה משווים.** שני הסכומים נלקחים **באותו שלב**: אחרי הזיכויים והמס הקבוע, ו**לפני** זיכוי מס זר (`ZIKCHUL`).

- `SAVING-MASNIF` = `BMAS + IMAS` של החישוב הנפרד (שורה 9639).
- `BMAS` — של החישוב המאוחד, לפני `SACHMAS = BMAS − ZIKCHUL`.

כלומר ההשוואה **לא** על המס הסופי (`SACHMAS`). אם זיכוי המס הזר שונה בין שני החישובים, ייתכן שהבחירה לא תהיה הזולה ביותר במס הסופי. (נמצא בקריאת הקוד; לא נבדק בריצה.) · רשום גם ב־[ממצאים](76-findings.md) (מ7).

**(ב) מתי נשאר נפרד בלי קשר לסכומים.**

| תנאי | משמעות |
|---|---|
| `BMAS NOT < SAVING-MASNIF` | המאוחד יקר יותר **או שווה** — בשוויון, נפרד |
| `TOFES-MEKUZAR = 137` | טופס מקוצר |
| `SW-BKIBUZ > 0` / `SW-IKIBUZ > 0` | הכנסה של אחד מבני הזוג מועברת לקיבוץ (קודים 369 / 370) |

**(ג) מה מוחזר כשנשאר נפרד.** `SAVING-HISHNIF` הוא עותק של `RESHUMA` כולה ([847](847-hishnif-shahar.md) (א)): הכותרת, השדות, ו**היומן** (`NIGHD`, `KHD`, `SHD`). לכן כל שורות היומן שהמאוחד כתב **נמחקות**, ושורות היומן של הנפרד (600+ ו־700+) חוזרות. המס לכל נספח (`MAS-SOFI-TAV`) נמצא מחוץ ל־`RESHUMA`, ולכן מוחזר בלולאה נפרדת.

גם תוצאות המס עצמן נמצאות בתוך `RESHUMA` — `HISHUV` (שורה 2342), `BMAS` (2365), `IMAS` (2368), `MHBAS` (2375), `ZIKCHUL` (2434), `SACHMAS` (2486) — ולכן חוזרות לערכים של הנפרד. **מה שלא חוזר** הם שדות עבודה מחוץ ל־`RESHUMA` (למשל `MASTABB1`, `EZ-…`, `E-…`, `SAVING-…`). `HACOL` ([חלק 6](26-foreign-finalisation.md)) ממשיך משם; אם הוא קורא שדה עבודה כזה, הוא יראה ערך של המאוחד. זה ייבדק בשלב הסיום (85x).

**(ד) סימון התוצאה ב־`HISHUV`.**

| `EZ-HISHUV` | נבחר | `HISHUV` |
|---|---|---|
| 1 או 9 | נפרד | נשאר כפי שהיה ב־`RESHUMA` הנפרדת (1 / 9) |
| 1 או 9 | מאוחד | **4** |
| 6 | נפרד | נשאר (6) |
| 6 | מאוחד | **9** |
| 2 או 7 | — (חובה) | נשאר (2 / 7) |

שימו לב: **9** הוא גם סוג חישוב בקלט (נפרד/משפחתי) וגם הסימון "מאוחד נבחר" כשהקלט היה 6. רק לפי `HISHUV` אי אפשר לדעת מה קרה; צריך גם את סוג החישוב המקורי (`IN-HISHUV`).

## מה יישבר אם תשנו

- **`NOT <` הוא כלל השוויון.** שינוי ל־`>` יבחר מאוחד בשוויון — והיומן, ה־`HISHUV` ופירוט הנספחים ישתנו בהתאם.
- **בסיס ההשוואה.** מעבר להשוואה על `SACHMAS` (אחרי זיכוי מס זר) הוא שינוי מהותי. `SACHMAS` של הנפרד שמור בתוך `SAVING-HISHNIF`, אבל לא בשדה נפרד כמו `SAVING-MASNIF`.
- **שדה חדש בפלט מחוץ ל־`RESHUMA`** — אם צריך לחזור לערך הנפרד, צריך שמירה ושחזור ידניים, כמו `MAS-SOFI-TAV`.
- **ערכי `HISHUV` 4 / 9** נקראים במערכות אחרות ([74](74-data-structures.md) §5). שינוי בהם הוא שינוי בממשק.
- **קיבוץ וטופס מקוצר** — המאוחד עדיין **מחושב** בשני המקרים (רק לא נבחר). זה בזבוז, אבל גם הגנה: אם מישהו יסיר את התנאי, החישוב כבר קיים.

## קישורים

[HISHNIF-SHAHAR](847-hishnif-shahar.md) (השמירה) · [HISHMESH-SHAHAR](848-hishmesh-shahar.md) (המאוחד) · [EX-SIKUMHACH](840-ex-sikumhach.md) · [חלק 5 §5](25-separate-joint-engines.md#5-ההשוואה--בחירת-התוצאה-הזולה-יותר) · [חלק 6](26-foreign-finalisation.md) (`HACOL`) · [נספח ב׳](91-appendix-output-codes.md) · *[מדריך שינוי](73-change-guide.md)*.

<!-- nav:start -->

---

**הקודם:** [HISHMESH-SHAHAR — המנוע המאוחד](848-hishmesh-shahar.md) · [תוכן העניינים](../README.md#תוכן-העניינים) · **הבא:** [HUZHISH — מנוע תושב החוץ](850-huzhish.md)

<!-- nav:end -->
