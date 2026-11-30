---
title: REVAH-AFT-KIZUZH — הרווח אחרי הקיזוז ודירת מגורים
level: רמה 4 · פסקה · רווחי הון
group: רמה 4 — פסקאות
order: 824
---

# `REVAH-AFT-KIZUZH` + `DIRAT-MEGORIM` — הרווח אחרי הקיזוז

> **📍 מיקום בקוד**
> `REVAH-AFT-KIZUZH`: שורות **4193–4237** · נקראת מ־[AZMAI-GV](820-azmai-gv.md), פעם לכל נספח (`VARYING I … UNTIL I > BNISPACHIM`), אחרי שכל הנספחים עברו קליטה וקיזוז.
> `DIRAT-MEGORIM`: שורות **4326–4342** · נקראת מתוכה רק לנספח של דירת מגורים (`ISKA-RH = 50`).

## התפקיד — מה היא עושה ולמה

אחרי הקיזוז, כל נספח מחזיק את סלי הרווח שלו נטו. הפסקה הזו סוגרת את החשבון של כל נספח בארבעה צעדים:

1. **צבירת רווח עם פטור משבח** — סוכמת את הרווח הריאלי של נספחים שיש להם אחוז פטור משבח, בשלושה צוברים: של הרשום, של בן/בת הזוג, ושל שניהם יחד. הצוברים האלה ישמשו את [חישוב הפטור הממוצע](825-ahuz-memuza.md).
2. **הרווח הכולל** — מחברת את כל סלי הרווח של הנספח, ולוקחת את הגבוה מבין הסכום הזה לבין הרווח הכולל שכבר היה רשום.
3. **דירת מגורים** — לנספח מסוג 50, צוברת את הרווח (בלי החלק האינפלציוני) לפי בעלות.
4. **שני מסים "קבועים"** — מס התקרה (`MAS-GAG-TAV`) ומס 10% על הרווח האינפלציוני (`MAS-INF-TAV`). [MISUI-HON](822-misui-hon.md) תשתמש בהם בהמשך, בתוך מנועי החישוב.

## איפה זה יושב בתמונה הגדולה

```mermaid
graph TD
  AZ["AZMAI-GV · אחרי KLITAT-REVAHON לכל הנספחים"] --> R["REVAH-AFT-KIZUZH · נספח I"]
  R --> P{"AHUZ-PTOR-SHEV > 0 ו־SHEUR-MAS-GAG-TAV = 50?"}
  P -->|"כן"| SUM["צבירה ל־BSAC / ISAC / MSAC-REV-REALI-PTORSHEV · הדלקת מתגים"]
  P -->|"לא"| K
  SUM --> K["REVAH-KOLEL-TAV = max(קיים, סכום הסלים)"]
  K --> D{"ISKA-RH = 50?"}
  D -->|"כן"| DM["DIRAT-MEGORIM"]
  D -->|"לא"| T
  DM --> T["MAS-GAG-TAV · MAS-INF-TAV"]
  T --> MH["MISUI-HON · בתוך כל מנוע"]
  SUM -.-> AV["BAHUZ / IAHUZ / MAHUZ-MEMUZA"]
```

## מה נכנס ומה יוצא

- **נכנס (לכל נספח `I`):** סלי הרווח אחרי קיזוז — `REVAH-REALI-TAV`, `REVAH-REALI-25-TAV`, `REVAH-REALI-SHINUY-TAV`, `REVAH-INF-TAV`, ורווחי חו״ל (`REVAH-REALI-15/20/35-ERC`, `REVAH-REALI-20-ZAR`, `REVAH-REALI-30`); `REVAH-KOLEL-TAV`; `AHUZ-PTOR-SHEV` (אחוז פטור משבח); `SHEUR-MAS-GAG-TAV` (שיעור מס התקרה); `SIMUN-RH-TAV` (בעלות: 2 רשום, 3 בן/בת זוג, 0 משותף); `ISKA-RH`; `DIRAT-MEGORIM-SHEV`.
- **יוצא:** `REVAH-KOLEL-TAV` מעודכן; `MAS-GAG-TAV`; `MAS-INF-TAV`; הצוברים `BSAC/ISAC/MSAC-REV-REALI-PTORSHEV` והמתגים `BSW/ISW/MSW-YESH-PTOR-SHEV`; `SACH-DIRAT-MEGORIM-MESHUT` / `SACH-DIRAT-MEGORIM-BENZUG`.

## הקוד, מוסבר

**(א) צבירת רווח עם פטור משבח.** שלושה תנאים כמעט זהים. הראשון לנספחים של הרשום, השני של בן/בת הזוג, והשלישי **בלי בדיקת בעלות** — כלומר כל הנספחים יחד:

`📄 SHSHAZ22-Karin.TXT · שורה 4194`

```cobol
IF AHUZ-PTOR-SHEV (I) > 0 AND SIMUN-RH-TAV (I) = 2 AND SHEUR-MAS-GAG-TAV (I) = 50
   COMPUTE BSAC-REV-REALI-PTORSHEV = BSAC-REV-REALI-PTORSHEV +
           REVAH-REALI-TAV (I) + REVAH-REALI-25-TAV (I) + REVAH-REALI-SHINUY-TAV (I)
   MOVE 1 TO BSW-YESH-PTOR-SHEV
END-IF.
… SIMUN-RH-TAV (I) = 3  → ISAC-… · ISW-…
… (בלי SIMUN-RH-TAV)    → MSAC-… · MSW-…
```

שימו לב לשני דברים. נספח בבעלות משותפת (`SIMUN-RH-TAV = 0`) נכנס רק לצובר `M`. ו־`M` הוא **סך כל הנספחים של בני הזוג**, לא רק הנספחים המשותפים. (ב[חלק 2](22-capital-gains.md) הוא תואר כ"החלק המשותף"; הקוד מראה שהוא כולל הכול.) התנאי `SHEUR-MAS-GAG-TAV = 50` נבדק כפשוטו; את משמעות השיעור 50 לעניין הפטור לא אימתנו מול מקור חיצוני.

**(ב) הרווח הכולל — הגבוה מבין השניים.**

`📄 SHSHAZ22-Karin.TXT · שורה 4218`

```cobol
COMPUTE REVAHON-KOLEL-EZ = REVAH-REALI-TAV (I) + REVAH-INF-TAV (I) + REVAH-REALI-25-TAV (I)
        + REVAH-REALI-20-ERC (I) + REVAH-REALI-15-ERC (I) + REVAH-REALI-35-ERC (I)
        + REVAH-REALI-20-ZAR (I) + REVAH-REALI-30 (I) + REVAH-REALI-SHINUY-TAV (I).
IF REVAHON-KOLEL-EZ > REVAH-KOLEL-TAV (I)
   MOVE REVAHON-KOLEL-EZ TO REVAH-KOLEL-TAV (I).
```

`REVAH-KOLEL-TAV` מגיע מוכן מהמערכת הקוראת. הפסקה מחליפה אותו רק אם סכום הסלים **גדול** ממנו — כלומר היא לעולם לא מקטינה אותו. מאחר שהסלים כבר עברו קיזוז, נספח שהיו בו הפסדים יישאר עם הרווח הכולל **שלפני** הקיזוז, אם זה היה הערך שנשלח. ייתכן שזה מכוון (מס התקרה מחושב על הרווח הכולל) — לא אומת.

**(ג) דירת מגורים — `DIRAT-MEGORIM`.** רק לנספח מסוג 50 שסומן `DIRAT-MEGORIM-SHEV = 1`. הרווח בלי החלק האינפלציוני נצבר לפי בעלות:

`📄 SHSHAZ22-Karin.TXT · שורה 4326`

```cobol
IF SIMUN-RH-TAV (I) = 2
   IF DIRAT-MEGORIM-SHEV (I) = 1
      COMPUTE SACH-DIRAT-MEGORIM-MESHUT =
              SACH-DIRAT-MEGORIM-MESHUT + REVAH-KOLEL-TAV (I) - REVAH-INF-TAV (I) …
IF SIMUN-RH-TAV (I) = 3
   … SACH-DIRAT-MEGORIM-BENZUG …
```

- **השם מטעה:** `…-MESHUT` צובר את נספחי **הרשום** (בעלות 2), לא את המשותפים. הערה מוערת בשורה 4298 מפרשת את קודי הבעלות כ־"2-BAAL 3-ISHA, 0-MESHUT".
- **נספח בבעלות משותפת (0) לא נצבר באף אחד מהשניים.**
- הצוברים נקראים בהמשך ב־`MATAN-KNASOT`, `MATAN-KNASOT-I`, `SANK1-2` ו־`BEFHEMSHECH1-SOF`.

**(ד) שני המסים.**

`📄 SHSHAZ22-Karin.TXT · שורה 4232`

```cobol
COMPUTE MAS-GAG-TAV (I) = REVAH-KOLEL-TAV (I) * SHEUR-MAS-GAG-TAV (I) / 100.   ← מס תקרה
COMPUTE MAS-INF-TAV (I) ROUNDED = REVAH-INF-TAV (I) * 0.1.                     ← 10% על האינפלציוני
```

שיעור 10% על הרווח האינפלציוני כתוב בקוד **כמספר קבוע** (0.1). `MISUI-HON` מוסיפה את `MAS-INF-TAV` לצובר המס של כל מנוע.

## מה יישבר אם תשנו

- **`REVAH-KOLEL-TAV` רק עולה.** שינוי ל"קח תמיד את הסכום" ישנה את מס התקרה בנספחים עם הפסדים ואת סכומי דירת המגורים.
- **שלושת הצוברים (`B`/`I`/`M`) חייבים להישאר מסונכרנים** — אותם רכיבי רווח באותו תנאי. [שגרות הממוצע](825-ahuz-memuza.md) מחלקות כל נספח בצובר המתאים; צובר שסוכם אחרת ייתן אחוזים שלא מסתכמים נכון.
- **שיעור ה־10% קבוע בקוד.** שינוי חקיקה בשיעור הזה מחייב שינוי כאן (שורה 4235), ובדיקה של [MISUI-HON](822-misui-hon.md).
- **נספחים משותפים בדירת מגורים** אינם נצברים. אם זה פער אמיתי, התיקון כאן — אבל קודם יש לבדוק איך הצוברים משמשים ב־`MATAN-KNASOT`.
- **`REVAHON-KOLEL-EZ`** הוא שדה עזר משותף (`SDOT-EZER`). אל תסמכו על ערכו מחוץ לפסקה.

## קישורים

[חלק 2 §5](22-capital-gains.md#5-חישוב-הרווח-לאחר-הקיזוז--revah-aft-kizuzh) ו־[§6.1](22-capital-gains.md#61-dirat-megorim--דירת-מגורים) (הסיפור) · [קיזוז הפסדים](823-kizuz-hefsedim.md) (מה קרה לסלים קודם) · [ממוצע הפטור](825-ahuz-memuza.md) (מה עושים עם הצוברים) · [MISUI-HON](822-misui-hon.md) (המיסוי במנועים) · [AZMAI-GV](820-azmai-gv.md).

<!-- nav:start -->

---

**הקודם:** [RIKUZ / KIZUZ-HEFSEDIM-HON — ריכוז הפסדים וקיזוזם](823-kizuz-hefsedim.md) · [תוכן העניינים](../README.md#תוכן-העניינים) · **הבא:** [BAHUZ / IAHUZ / MAHUZ-MEMUZA — ממוצע משוקלל של הפטור משבח](825-ahuz-memuza.md)

<!-- nav:end -->
