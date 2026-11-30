---
title: MATAN-KNASOT / HAFHET / SIKBAS-SHA — סיום מנוע היחיד
level: רמה 4 · פסקה · מנועים
group: רמה 4 — פסקאות
order: 846
---

# `MATAN-KNASOT` → `HAFHET` → `SIKBAS-SHA` — מהמס לפני זיכויים למס הסופי

> **📍 מיקום בקוד**
> שורות **6542–7000**, רצף אחד בנפילה: `MATAN-KNASOT` (6542) → `HAFHET` / `NEXTMAS` / `LASTMAS` (6811–6828) → `HAFHETSF` (6829) → `SIKBAS-SHA` (6854) → `GO TO HACOL` (7000).
> מגיעים ב־`GO TO MATAN-KNASOT` מ־[845](845-hishuv-hanacha.md) (שורה 5766). **גם מנוע תושב החוץ מגיע לכאן** — הוא קופץ ל־`NEXT-HISHHUZ` (5703) ועובר את 845 ואת כל הדף הזה ([850](850-huzhish.md)).

## התפקיד — מה היא עושה ולמה

למרות השם ("מתן קנסות"), זה החלק הארוך של סוף המנוע, ויש בו שבעה צעדים:

1. **קנס על אי־ניהול ספרים** (20% / 10%) → נוסף לשורה 1.
2. **מס יסף** (3% מעל 663,240) ו**מס בשיעור קבוע** על דיבידנד וריבית → נוספים לשורה 18.
3. **הגבלת ארבעה זיכויים** למס על ההכנסה הרגילה, וצירופם לסך הזיכויים.
4. **`HAFHET` — הפחתת הזיכויים מהמס**, שורה אחר שורה.
5. **סיכום:** `BMAS` = סך המס אחרי זיכויים; `MHBAS` = בסיס המקדמות.
6. **מס קבוע שהזיכויים לא נוגעים בו** (שכר דירה, הימורים, פנסיה…) → נוסף ל־`BMAS` **אחרי** הזיכויים. אחר כך זיכוי מס זר → `SACHMAS`.
7. **סימון המנוע** ב־`HISHUV`, וקפיצה ל־`HACOL`.

## איפה זה יושב בתמונה הגדולה

```mermaid
graph TD
  A["845 · GO TO MATAN-KNASOT"] --> K["קנס ספרים → MASTABB1(1) · 616"]
  K --> Y["מס יסף 3% · 657"]
  Y --> F18["MASTABB1(18) += יסף + דיבידנד + ריבית · 618–666"]
  F18 --> CAP["הגבלת BYELED · BZIKPAOT · BHAYAL · BZIKSFAR → S-WORK-10"]
  CAP --> HF["HAFHET · זיכויים מופחתים משורה 1, ואז 2, … 21"]
  HF --> SUM["MASHON-TELEM · SIKUMMAS → BMAS · SIKBAS-SHA → MHBAS"]
  SUM --> FIX["BMAS += שכר דירה, הימורים, פנסיה … (בלי זיכויים)"]
  FIX --> CH["זיכוי מס זר → SACHMAS"]
  CH --> HAC["HISHUV = 5 / 0 · GO TO HACOL"]
```

## מה נכנס ומה יוצא

- **נכנס:** `MASTABB1(1…21)` ([843](843-masrout.md), [845](845-hishuv-hanacha.md)); `S-WORK-10` ו־`BTOTZIK` ([844](844-zik-family.md)); `BHACHLONIHEL` (קוד 152), `BHACHLONIHELB` (162); `BTOTHMNIK`, `BTOTNIK`; `EZRA-…` ([842](842-bef-b-sha.md) (ב)); ההכנסות בשיעור קבוע; `BREV-KASPI` (032), `YAHALOM191`, `CHUL442`; הקבועים `TIKRAT-YESEF` (663,240), `HEVMAS` (23%), `MASMERAVI` (47%), `AHUZ-REVKASPI` (17%).
- **יוצא:** `BMAS` — המס אחרי זיכויים; `SACHMAS` — המס הסופי אחרי זיכוי מס זר; `MHBAS` — בסיס המקדמות; `BYESEF`; `MASLIFZIK` / `BMASLIFZIK` — המס לפני זיכויים; `MAS-SOFI-TAV(I)` — המס הסופי לכל נספח; `HISHUV`; שורות יומן 616–666, 844.

## הקוד, מוסבר

**(א) קנס אי־ניהול ספרים.**

`📄 SHSHAZ22-Karin.TXT · שורה 6543`

```cobol
COMPUTE AVODA-GV ROUNDED = 0.20 * (BHACHLONIHELB - BTOTNIK).
IF AVODA-GV < 0   COMPUTE AVODA-GV ROUNDED = 0.10 * (BHACHLONIHEL + AVODA-GV / 0.20)
ELSE              COMPUTE AVODA-GV ROUNDED = 0.10 * BHACHLONIHEL + AVODA-GV.
ADD AVODA-GV TO MASTABB1 (1).                       ← יומן 616
```

20% על הכנסת קוד 162 אחרי הניכויים, ו־10% על קוד 152. אם הניכויים גדולים מהכנסת 162, היתרה מקטינה את הבסיס של קוד 152.

**(ב) מס יסף.** `BTOTYESEF` = `BTOTHMNIK` − שבח דירת מגורים פטור (`SACH-DIRAT-MEGORIM-MESHUT`) + רווח ריאלי מפריסה + `SACH-RARAL-LYESEF-MESHUT` − `EZRA-DIVMAHUTI-320`. מעל `TIKRAT-YESEF`: 3%, ביומן 657.

**(ג) שורה 18 — מס בשיעור קבוע שעוד יעבור זיכויים.**

`📄 SHSHAZ22-Karin.TXT · שורה 6576`

```cobol
MOVE MASTABB1 (18) TO LIFZIKPATENT.
COMPUTE MASTABB1 (18) ROUNDED = MASTABB1 (18) + BYESEF.
COMPUTE MASTABB1 (18) ROUNDED = MASTABB1 (18) + EZRA-BDIVIDEND * 0.15.
…  + EZRA-DIVMUADAF-173 * 0.20   + EZRA-DIVZARA-174 * HEVMAS / 100
   + EZRA-HALUKA355 * 0.25        + EZRA-HALUKA356 * 0.30   + EZRA-DIVMAHUTI-320 * 0.25
   + HACHKABLAN128 * 0.10         + EZRA-RIB10-074 * 0.10   + EZRA-RIB10-076 * 0.10
   + EZRA-RIB15-078 * 0.15        + EZRA-RIB20-126 * 0.20   + EZRA-RIB25-142 * 0.25
   + EZRA-RIB20-067 * 0.20        + EZRA-RIB25-157 * 0.25   + EZRA-DIV25-141 * 0.25
   + EZRA-DIV30-055 * 0.30        + EZRA-BHACH35-050 * 0.35 + EZRA-DIV12-B231 * 0.12
```

שורה 18 היא במקור הקומה של הכנסות פטנט ([842](842-bef-b-sha.md)). כאן היא משמשת **סל** לכל המס הקבוע שעוד יעבור זיכויים. אחר כך נרשמת ביומן שורה לכל סוג: `SW-TAB` + 18 … + 66 (ראו [נספח ב׳](91-appendix-output-codes.md)).

**(ד) הגבלת ארבעה זיכויים.**

`📄 SHSHAZ22-Karin.TXT · שורה 6766`

```cobol
PERFORM SICUM-MAS THRU EX-SICUM-MAS.              ← MASLIFZIK = סכום שורות 1–21
IF BTOTRAGILY > 0
    PERFORM MAS-REGILIM THRU EX-MAS-REGILIM        ← שורה 1 (+19, +20 אם יש מחקר/חקלאות)
    COMPUTE AVODA-RH ROUNDED = SIKUM-HACHISHI-RASHUM / BTOTRAGILY
    COMPUTE AVODA-GV ROUNDED = AVODA-RH * MASREGILIM.
IF BZIKPAOT > AVODA-GV   MOVE AVODA-GV TO BZIKPAOT.      … וכך BYELED, BHAYAL, BZIKSFAR
ADD BZIKPAOT TO S-WORK-10 BTOTZIK.   ADD BHAYAL …   ADD BZIKSFAR …
```

כל אחד מהזיכויים האלה מוגבל, **בנפרד**, למס על ההכנסה הרגילה כפול חלקה של ההכנסה מיגיעה אישית. (בני 16–17 פטורים מההגבלה של `BHAYAL`.)

**(ה) `HAFHET` — הזיכויים "אוכלים" את המס.**

`📄 SHSHAZ22-Karin.TXT · שורה 6811`

```cobol
HAFHET.   MOVE 1 TO I28.
NEXTMAS.  COMPUTE AVODA-GV = MASTABB1 (I28) - S-WORK-10.
          …
          IF AVODA-GV > 0   GO TO LASTMAS.            ← השורה מכסה את יתרת הזיכויים
          MULTIPLY -1 BY AVODA-GV.
          MOVE AVODA-GV TO S-WORK-10.                  ← יתרת הזיכויים לשורה הבאה
          MOVE 0 TO MASTABB1 (I28).
          ADD 1 TO I28.   IF I28 > 21 GO TO HAFHETSF.   GO TO NEXTMAS.
LASTMAS.  MOVE AVODA-GV TO MASTABB1 (I28).
```

- **הסדר:** קודם המס על ההכנסה הרגילה (שורה 1), אחר כך רווחי ההון (2–15), ואחר כך 16–21 — כולל שורה 18 עם היסף, הדיבידנד והריבית.
- **זיכוי שלא נוצל נעלם.** אם הזיכויים גדולים מכל 21 השורות, היתרה לא נשמרת.
- **`S-WORK-10` משנה משמעות.** לפני `HAFHET` — סך הזיכויים. בתוכה — יתרת הזיכויים. (הסכום המקורי נשמר ב־`EZER-ZIK1` ו־`BTOTZIK`.)

**(ו) סיכום.**

- `MASHON-TELEM` — לכל נספח: `MAS-SOFI-TAV(I)` מוקטן למה שנשאר בשורה שלו אחרי הזיכויים; `MASHON` = סך מס רווחי ההון (בלי סוגים 53, 54, 60, 61, 63, 64).
- `SIKUMMAS` — `BMAS` = סכום 21 השורות.
- `SIKBAS-SHA` — **`MHBAS`, בסיס המקדמות:** המס על שורה 1 אחרי זיכויים (בלי זיכוי התרומות), ועוד 35% מ־`BHACHMEHKAR`, ועוד שורה 20 (חקלאות).
- **מוסד כספי** — 17% מקוד 032 (`MAS-KASPI`, יומן 844).
- **קוד 053** (`BHACHMUGBAL`) — כשיש, `BTIPUL-053-ZIK` (שורה 17665, [868](868-sikum-mas.md) (ו)) **מחשבת מחדש את `BMAS`**: 35% על ההכנסה, ונגדה רק נקודות התושב והאישה (`BNEK-ZIK-053`).

**(ז) מס קבוע שאחרי הזיכויים.**

`📄 SHSHAZ22-Karin.TXT · שורה 6953`

```cobol
COMPUTE BMAS = CHUL442 + BMAS.
IF IN-MIS-NIG-CHUL > 0   …  PERFORM HISHUV-ZIKCHUL THRU EX-HISHUV-ZIKCHUL.
COMPUTE BMAS ROUNDED = (HACHDIRA222 * 0.10) + BMAS.      ← שכר דירה למגורים
COMPUTE BMAS ROUNDED = (HACHDIRA225 * 0.15) + BMAS.      ← שכר דירה בחו״ל
COMPUTE BMAS ROUNDED = (HACHHIMUR227 * 0.35) + BMAS.     ← הימורים
… ENRGIA335 * 0.31 · HACHPENSIA329 * 0.20 · MILUIM-115 * 0.25 · HACH229 * 0.70
… HACHNEMANUT * MASMERAVI · HACHMEUH123 * 0.40 · MAS-KASPI · YAHALOM191
COMPUTE SACHMAS = BMAS - ZIKCHUL.                         ← זיכוי מס זר (ועוד קוד 188)
IF SACHMAS < 0   MOVE 0 TO SACHMAS   MOVE BMAS TO ZIKCHUL.
```

**הבדל חשוב:** המס על ריבית ודיבידנד נכנס **לפני** `HAFHET` (שורה 18), ולכן זיכויים יכולים להפחית אותו. המס על שכר דירה, הימורים, פנסיה וכו׳ נכנס **אחרי**, ולכן זיכויים לא נוגעים בו.

**(ח) סימון וסיום.**

```cobol
IF EZ-HISHUV = 6        MOVE 0 TO HISHUV.
IF EZ-HISHUV = (1 OR 9) MOVE 5 TO HISHUV.
GO TO HACOL.
```

## מה יישבר אם תשנו

- **מיקום של מס חדש בשיעור קבוע** הוא החלטה מהותית: לפני `HAFHET` (שורה 18) — זיכויים יפחיתו אותו; אחרי (`BMAS +`) — לא. הכנסה כזו צריכה גם שורת יומן, ומקום ברשימות של [841](841-hishyahid-shahar.md) (רצפה) ושל [842](842-bef-b-sha.md) (הוצאה מהשכבות).
- **השיעורים כתובים בתוך הקוד** (0.10, 0.15, 0.35, 0.70 …), כל אחד פעמיים — פעם לחישוב ופעם ליומן, ובארבעת המנועים.
- **`TIKRAT-YESEF`** הוא ערך שנתי. בסיס היסף מחריג את שבח הדירה הפטור; הסרת ההחרגה תמסה רווח פטור.
- **`HAFHET` עוברת על 21 שורות** — שורה חדשה בטבלה (או שימוש בשורה 22) לא תקבל זיכויים.
- **`BTIPUL-053-ZIK` דורסת את `BMAS`.** קוד שמוסיף ל־`BMAS` לפני הקריאה שלה (שורה 6951) יאבד את התוספת כשיש קוד 053.
- **`HISHUV` = 5 / 0** — מנוע היחיד מסמן את עצמו כאן. `HACOL` ושלבי הפלט קוראים את הערך הזה.

## קישורים

[HISHUV-HANACHA](845-hishuv-hanacha.md) (מה קודם) · [ZIK…](844-zik-family.md) (הזיכויים) · [MASROUT](843-masrout.md) (`MASTABB1`) · [BEF-B-SHA](842-bef-b-sha.md) (`EZRA-…`) · [MISUI-HON](822-misui-hon.md) (`MAS-SOFI-TAV`) · [חלק 6](26-foreign-finalisation.md) (`HACOL`) · [נספח ב׳](91-appendix-output-codes.md) (קודי 616–666) · *[מדריך שינוי](73-change-guide.md)*.

<!-- nav:start -->

---

**הקודם:** [HISHUV-HANACHA / HAN-GIL60 — המדרגות הנמוכות כהנחה](845-hishuv-hanacha.md) · [תוכן העניינים](../README.md#תוכן-העניינים) · **הבא:** [HISHNIF-SHAHAR — המנוע הנפרד (שני מעברים)](847-hishnif-shahar.md)

<!-- nav:end -->
