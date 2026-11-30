---
title: ZIK… — משפחת שגרות הזיכוי במנוע היחיד
level: רמה 4 · משפחה · מנועים
group: רמה 4 — פסקאות
order: 844
---

# `ZIK…` — משפחת שגרות הזיכוי במנוע היחיד

> **📍 מיקום בקוד**
> שורות **5005–5700** — 22 שגרות ברצף, מ־`ZIKALMAN` ועד `ZIKTRUM143`. רובן נגמרות ב־`…SF. EXIT`, והקוד **נופל** מאחת לבאה; אף אחת לא נקראת ב־`PERFORM`.
> בסוף: `MOVE S-WORK-10 TO BTOTZIK` (שורה 5700), ואז `NEXT-HISHHUZ` (יומן טבלת המס, [843](843-masrout.md) (ו)).
> לכל מנוע יש עותק משלו עם סיומת (`ZIKGARUSHI-1`, `ZIKCX-2` …). הדף הזה מתאר את העותק של מנוע היחיד.

## התפקיד — מה היא עושה ולמה

זיכוי הוא סכום שמופחת **מהמס** (לא מההכנסה). השגרות כאן לא מפחיתות שום דבר — הן רק **מחשבות** את הזיכויים ומצרפות אותם לצובר אחד:

- **`S-WORK-10`** — סך כל הזיכויים. ההפחתה מהמס עצמו נעשית הרבה יותר מאוחר, ב־`HAFHET` ([846](846-matan-knasot.md)).
- **`BTOTZIK-NEK`** — רק הזיכויים שהם **נקודות זיכוי** (תושב, אישה, ילדים…), בנפרד מזיכויים באחוזים (תרומות, משמרות…).

רוב הזיכויים הם נקודות: מספר נקודות × `NEKUDA`. `NEKUDA` = 223 ₪ — ערך נקודה **לחודש** — ולכן ספירות הנקודות בקוד הן בחודשים: 12 = נקודה שנתית אחת, 24 = שתיים, 6 = חצי.

ארבעה זיכויים **לא** נוספים כאן. הם מחושבים כאן, אבל מצטרפים רק ב־[846](846-matan-knasot.md), אחרי שהם מוגבלים למס על ההכנסה הרגילה: `BYELED` (כשקוד 066 דולק), `BZIKPAOT`, `BHAYAL`, `BZIKSFAR`.

## איפה זה יושב בתמונה הגדולה

```mermaid
graph TD
  A["842 · BEFMAS-SHA-BSF · המס לפני זיכויים"] --> F["ילדים ומשפחה · ZIKALMAN … ZIKGARUSH"]
  F --> T["תושבות · ZIKTOSHAV · ZIKOLE · ZIKCHOZER · ZIKYSHV…"]
  T --> P["אישיים · ZIKYELED42 · ZIKRIPUY · ZIKHAYAL · ZIKNAAR · ZIKTOAR"]
  P --> W["באחוזים · משמרות · גמל · תרומות · ZIKCRET · ZIKTRUM143"]
  W --> S["BTOTZIK = S-WORK-10"]
  S --> N["NEXT-HISHHUZ · BEFMAS-SHA-B · 845"]
  S -.->|"BYELED · BZIKPAOT · BHAYAL · BZIKSFAR"| CAP["846 · הגבלה ואז צירוף"]
  N --> H["846 · HAFHET · הפחתה מהמס"]
```

## מה נכנס ומה יוצא

- **נכנס:** דגלים ומספרים שנטענו מהטופס ([813](813-rnnn-handlers.md)) — למשל `FALMAN` (קוד 026), `FTOSHAV` (020), `MTOSHAV` (חודשי תושבות), `OLEB` (044), `CHOZERB` (235), `FYELED42` (023), `BRIPUY` (132), `BZIKC` (037, 046, 364), `BZIKSP` (038), `BZIKTRUM143` (143), `SW-66` (066); מתגי מין וקיבוץ (`IN-KOD-MIN-RASHUM`, `SW-BKIBUZ`); הכנסות ממנוע היחיד (`BTOTHMNIK`, `BTOTNIK`, `BTOTLIFEL`); קבועי `TABNIK22` (שורה 1589).
- **יוצא:** `S-WORK-10` → `BTOTZIK`; `BTOTZIK-NEK`; `BNEK-ZIK-053`; סכומי זיכוי בודדים (`BYELED`, `BTOSHAV`, `BZIKC` …); שורות יומן 821, 836, 837, 838, 886, 887.

## הקוד, מוסבר

**(א) הדפוס.** כמעט כל שגרה נראית כך:

`📄 SHSHAZ22-Karin.TXT · שורה 5188`

```cobol
ZIKTOSHAV.  IF FTOSHAV = 0   GO TO ZIKTOSHAVSF.            ← לא זכאי → לשגרה הבאה
            COMPUTE BTOSHAV ROUNDED = NEKUDA * NEKTOSHAV.     ← 24 = 2 נקודות
            COMPUTE BTOSHAV ROUNDED = BTOSHAV + NEKUDA * 3.   ← ועוד רבע נקודה
            IF MTOSHAV > 0
               COMPUTE BTOSHAV ROUNDED = BTOSHAV * MTOSHAV / 12.   ← לפי חודשי תושבות
            ADD BTOSHAV TO S-WORK-10.
            ADD BTOSHAV TO BTOTZIK-NEK.
ZIKTOSHAVSF.  EXIT.
```

**(ב) הקטלוג.** לפי סדר הביצוע. המשמעות נגזרת משמות השדות ומ[נספח א׳](90-appendix-field-codes.md) — שמות השגרות בתעתיק, ולא תמיד ברור מהם הסעיף בחוק.

| שגרה | מה מחשבת | איך | נוסף ל־ |
|---|---|---|---|
| `ZIKALMAN` | ילדים של הורה אלמן/ה (`FALMAN`) | נקודות ([865](865-nek-yeled-2012.md)) לפי `HISHUV-NEK-YELED-YAHID-2012` (או `HISHUV-NEK-YELED-MISH-2012` כשיש ילדים במשמורת), לפי חודשי תושבות; כש־`FALMAN = 1`, או 2 עם `SW-HORE-YAHID` — ועוד נקודה (`BYELED-HADHORI`) | `S-WORK-10`, `NEK` |
| `ZIKYELED` | ילדים | עם קוד 066: `BYELED` (נקודות ילדים, `HISHUV-NEK-YELED-NIFRD-2012`). בלי 066 ובלי `FALMAN`: רק `BZIKPAOT` (פעוטות) | מאוחר — 846 |
| `ZIKOVEDET-NES` | אישה (`IN-KOD-MIN-RASHUM = 2`), לא בקיבוץ | `NEKISHA` = 6 → חצי נקודה | `S-WORK-10`, `NEK`, `053` |
| `ZIKGARUSHI` | `FGARUSHI` (קוד 028) | `NEKWIFE` = 12 → נקודה | `S-WORK-10`, `NEK` |
| `ZIKGARUSH` | `FGARUSH` (קוד 029) | `NEKKALKALA` = 12, כפול האחוז מהקוד (ברירת מחדל 100%) | `S-WORK-10`, `NEK` |
| `ZIKTOSHAV` | תושב/ת ישראל | 2.25 נקודות, לפי חודשי תושבות | `S-WORK-10`, `NEK`, `053` |
| `ZIKOLE` | עולה (קוד 044) | נקודות לפי חודשים בשלוש תקופות (`BOLE4`, `BOLE6`, `BOLE12`) | `S-WORK-10`, `NEK` |
| `ZIKCHOZER` | תושב/ת חוזר/ת (קוד 235) | אותה נוסחה; יומן 886 | `S-WORK-10`, `NEK` |
| `ZIKYSHV` | יישוב מזכה — קוד 093 | **לא פעילה** — ראו (ג) | — |
| `ZIKYSHV287` | יישוב מזכה — קוד 287 | אחוז × הכנסה מיגיעה (אחרי ניכויים), עד תקרה לפי `KODTKR-287` (19 תקרות) | מאוחר — 846 (`BZIKSFAR`) |
| `ZIKYSHV096` | יישוב מזכה נוסף — קוד 096 | אותה נוסחה, **מוסיפה** ל־`BZIKSFAR` | מאוחר — 846 |
| `ZIKYELED42` | ילדים נטולי יכולת (קוד 023) | `NEKBOY42` = 24 → 2 נקודות לכל ילד | `S-WORK-10`, `NEK` |
| `ZIKRIPUY` | `BRIPUY` (קוד 132 — החזקת בן משפחה במוסד) | 35% מהסכום שמעל 12.5% מ־`BTOTHMNIK` | `S-WORK-10` |
| `ZIKHAYAL` | חייל/ת משוחרר/ת | נקודה לחודש בתקופה הזכאית, או שתיים לפי משך השירות ומין | מאוחר — 846 (`BHAYAL`) |
| `ZIKNAAR` | גיל 16–17, לא בקיבוץ | נקודה, לפי חודשי תושבות — מתווספת ל־`BHAYAL` | מאוחר — 846 |
| `ZIKBACKWORK` | חזרה לעבודה | **לא פעילה** — ראו (ג) | — |
| `ZIKTOAR` | תואר אקדמי | `PERFORM CHISHUV-ZIK-BTOAR` (שורה 13313) — [864](864-chishuv-zik-btoar.md); שימו לב לערך הישן ב־`AVODA-GV` | בתוך השגרה |
| `BZIKMISHMAROT` | עבודה במשמרות | 15% מ־`BMISHMAROT`, עם תקרת הכנסה 131,520 ותקרת זיכוי 11,520 | `S-WORK-10` |
| `HISH-ZIKB` | גמל וקצבה | `PERFORM HEMGEM2` ([862](862-gemyahid.md)) ו־`CHISHUV-ZIK-BGEMEL` (שורה 12702, [863](863-chishuv-zik-bgemel.md)); `ZIK-45` (יומן 836), `BZIK-NOSAF` (887) | `S-WORK-10` |
| `ZIKCX` | תרומות (`BZIKC`) | מעל 190; עד 9,517,000 ועד 30% מההכנסה; 35%. העודף ביומן 837 | `S-WORK-10` |
| `ZIKCRET` | זיכוי מיוחד (`BZIKSP`, קוד 038) | כמות שהיא; יומן 838 | `S-WORK-10` |
| `ZIKTRUM143` | הנצחה (קוד 143) | 30% | `S-WORK-10` |

(`NEK` = `BTOTZIK-NEK`; `053` = `BNEK-ZIK-053`.)

**(ג) שתי שגרות שלא עושות כלום בפועל.** הקלט שלהן לא נטען:

- **`ZIKYSHV`** בודקת את `EZ-BSFAR093`. ה־handler של קוד 093 (`R093`, שורה 3350) מסומן כהערה, ואין מקום אחר שכותב לשדה. לכן הוא תמיד 0 והשגרה יוצאת מיד.
- **`ZIKBACKWORK`** בודקת את `MM-BBACK-WORK`. גם השורה שטוענת אותו (2931) מסומנת כהערה.

(נמצא בקריאת הקוד; לא נבדק בריצה.) · רשום גם ב־[ממצאים](76-findings.md) (מ11).

**(ד) `ZIKYSHV287` דורסת, `ZIKYSHV096` מוסיפה.** `ZIKYSHV287` כותבת `COMPUTE BZIKSFAR = …`, ו־`ZIKYSHV096` כותבת `BZIKSFAR = BZIKSFAR + …`. כרגע זה לא משנה, כי `ZIKYSHV` (093) לא פעילה. אם יחזירו את קוד 093 — הזיכוי שלו יידרס.

**(ה) תרומות — `ZIKCX`.**

`📄 SHSHAZ22-Karin.TXT · שורה 5659`

```cobol
IF BZIKC NOT > RITZZIK   MOVE 0 TO BZIKC  GO TO ZIKCXSF.        ← עד 190 — אין זיכוי
IF BZIKC > ZIKCGAG       COMPUTE BZIKC-MOV = BZIKC - ZIKCGAG     ← מעל 9,517,000 — עודף
                         MOVE ZIKCGAG TO BZIKC.
COMPUTE EZRA ROUNDED = EZRA-TRUMOT * 0.30.                        ← עד 30% מההכנסה
IF BZIKC > EZRA   COMPUTE BZIKC-MOV = BZIKC-MOV + (BZIKC - EZRA)  MOVE EZRA TO BZIKC.
COMPUTE EZRA = BTOTLIFEL + (SACH-REALI-PARUS-MESHUT * 0.50).
COMPUTE EZRA1 = BZIKC + BMOP05.  SUBTRACT EZRA FROM EZRA1.
IF EZRA1 > 0   COMPUTE BZIKC = BZIKC - EZRA1.                     ← יחד עם מימון המחקר: עד מחצית
COMPUTE BZIKC ROUNDED = BZIKC * 0.35.
```

שימו לב: תרומות ומימון מחקר (`BMOP05`, ניכוי מ־[841](841-hishyahid-shahar.md)) חולקים תקרה משותפת — `BTOTLIFEL`, מחצית מההכנסה אחרי ניכויים.

## מה יישבר אם תשנו

- **השגרות נופלות זו לזו.** הוספת שגרה באמצע לא דורשת `PERFORM`, אבל `GO TO …SF` שמכוון לתווית הלא נכונה ידלג על כל מה שביניהן.
- **ארבעה עותקים.** כל שגרה קיימת גם במנוע הנפרד (שני בני הזוג), במאוחד ובתושב החוץ, עם סיומת שונה. שינוי בזיכוי = ארבעה שינויים.
- **`S-WORK-10` הוא גם סכום הזיכויים וגם משתנה עבודה** ב־`HAFHET` ([846](846-matan-knasot.md)). קוד שיקרא אותו אחרי `HAFHET` יקבל משהו אחר.
- **`NEKUDA` ותקרות הזיכוי הם ערכי שנה** (`TABNIK22` ושורות 1590–1675): `NEKUDA`, `RITZZIK`, `ZIKCGAG`, `TIKMISHNEW`, `TIKZIKMISH15`, `TKRYSHV1…19`, `AHUZTIKRARIPUY`.
- **"נקודה" בקוד = 12 חודשים.** קבוע חדש של נקודות צריך להיכתב בחודשים (1.5 נקודות = 18).
- **שגרות לא פעילות** (`ZIKYSHV`, `ZIKBACKWORK`) — לפני מחיקה או הפעלה, בדקו את העותקים במנועים האחרים.

## קישורים

[BEF-B-SHA](842-bef-b-sha.md) (מה קודם) · [HISHUV-HANACHA](845-hishuv-hanacha.md) (מה אחר כך) · [MATAN-KNASOT / HAFHET](846-matan-knasot.md) (הגבלת הזיכויים והפחתתם מהמס) · [טעינה](813-rnnn-handlers.md) (מאיפה הדגלים) · [חלק 4 §6](24-individual-engine.md#6-זיכויים) · [נספח א׳](90-appendix-field-codes.md) · *[מילון מבני נתונים](74-data-structures.md)*.

<!-- nav:start -->

---

**הקודם:** [MASROUT — מס לפי מדרגות לכל קומת הכנסה](843-masrout.md) · [תוכן העניינים](../README.md#תוכן-העניינים) · **הבא:** [HISHUV-HANACHA / HAN-GIL60 — המדרגות הנמוכות כהנחה](845-hishuv-hanacha.md)

<!-- nav:end -->
