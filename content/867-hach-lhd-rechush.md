---
title: HACH-LHD-RECHUSH / HACH-LHD-CHUL — רישום רכוש וחו״ל ביומן
level: רמה 4 · פסקה · שגרות עזר
group: רמה 4 — פסקאות
order: 867
---

# `HACH-LHD-RECHUSH` / `HACH-LHD-CHUL` — רישום רכוש וחו״ל ביומן

> **📍 מיקום בקוד**
> `HACH-LHD-RECHUSH`: שורות **15156–15433**. נקראת פעם אחת — בסוף ההכנות (שורה 14799, [835](835-hem-hachanot.md) (ה)).
> `HACH-LHD-CHUL`: שורות **4127–4130** — מיד אחרי [HACH-LHD](861-hach-lhd.md). נקראת מ־63 ה־handlers של חו״ל (משפחת `Cnnn`, [814](814-teina-chul.md)).

## התפקיד — מה היא עושה ולמה

שתי שגרות שכותבות ליומן הפלט (`KHD` / `SHD`), כל אחת בגישה אחרת:

- **`HACH-LHD-CHUL`** — כמו `HACH-LHD`: מעתיקה **שורת קלט** אחת של חו״ל (קוד וסכום) ליומן, ברגע הטעינה.
- **`HACH-LHD-RECHUSH`** — רושמת את **הכנסות הרכוש אחרי הייחוס**. קודי הרכוש לא נרשמים בזמן הטעינה, כי ההכנות ([836](836-hachanot-maslulim.md), [837](837-hibur-rechush.md)) מעבירות אותם בין בני הזוג. רק אחרי שנקבע של מי כל הכנסה — היא רושמת כל שדה חיובי, תחת קוד הקלט שלו.

## איפה זה יושב בתמונה הגדולה

```mermaid
graph TD
  C["C401 … C431 · handlers של חו״ל"] --> HC["HACH-LHD-CHUL · קוד + סכום כפי שהגיעו"]
  P["הכנות · ייחוס הרכוש 836 / 837"] --> N["NEXT-HACHANOT-HISHUV"]
  N --> HR["HACH-LHD-RECHUSH · 54 שדות · רק > 0"]
  HC --> J["יומן KHD / SHD · NIGHD"]
  HR --> J
  J --> E["המנועים ממשיכים לכתוב · 600+ · 700+"]
```

## מה נכנס ומה יוצא

- **`HACH-LHD-CHUL` — נכנס:** `IN-NIG-COD-CHUL (J)`, `IN-NIG-SADE-CHUL (J)`. **יוצא:** שורת יומן.
- **`HACH-LHD-RECHUSH` — נכנס:** שדות הרכוש אחרי הייחוס. **יוצא:** עד 54 שורות יומן:

| קבוצה | קודים ביומן |
|---|---|
| צד הרשום (0xx / 1xx) | 59, 159, 167, 267, 367 |
| בן/בת הזוג (3xx) | 301–305, 308, 310–314, 322, 325, 328, 336, 338–341, 344–347, 357, 360, 052 |
| ריבית, דיבידנד ורכוש של הרשום | 050, 055, 067, 074, 115, 141, 157, 173, 174, 225, 227, 320, 329, 335, 355, 356 |
| שדות מסוכמים | 65 (`BMAFT`), 60 (`BDIVIDEND`), 53 (`BHACHMUGBAL`), 61 (`BPATENT`), 57 (`BPTORMK`) |
| מספר נספחים | 254 (`NISPACHIM-B`), 354 (`NISPACHIM-I`) |

## הקוד, מוסבר

**(א) `HACH-LHD-CHUL`.**

`📄 SHSHAZ22-Karin.TXT · שורה 4127`

```cobol
HACH-LHD-CHUL.
        ADD  1  TO  NIGHD.
        MOVE IN-NIG-COD-CHUL (J)   TO  KHD (NIGHD).
        MOVE IN-NIG-SADE-CHUL (J)  TO  SHD (NIGHD).
SOF-TEINA.
```

אין `EXIT` בסוף — הפסקה נגמרת כי `SOF-TEINA` מתחילה. גם `HACH-LHD` (שורה 4123) נגמרת כך, מיד לפני `HACH-LHD-CHUL`. זה עובד כל עוד קוראים לכל אחת ב־`PERFORM` של פסקה אחת. `PERFORM HACH-LHD THRU …` כלשהו יריץ את שתיהן ([861](861-hach-lhd.md)).

**(ב) `HACH-LHD-RECHUSH` — אותו בלוק 54 פעמים.**

`📄 SHSHAZ22-Karin.TXT · שורה 15157`

```cobol
IF EZ-NEHES059 > 0
    ADD  1           TO  NIGHD
    MOVE 59          TO  KHD (NIGHD)
    MOVE EZ-NEHES059 TO  SHD (NIGHD).
…
IF BMAFT > 0  ADD 1 TO NIGHD  MOVE 65 TO KHD (NIGHD)  MOVE BMAFT TO SHD (NIGHD).
…
IF NISPACHIM-I > 0  ADD 1 TO NIGHD  MOVE 354 TO KHD (NIGHD)  MOVE NISPACHIM-I TO SHD (NIGHD).
```

- **קוד ביומן = מספר הקוד בטופס**, אבל הסכום הוא **אחרי** הייחוס. למשל, שכירות משותפת (59) שעברה לבן/בת הזוג במקרה 4 של [836](836-hachanot-maslulim.md) תירשם תחת 301 ולא תחת 59.
- **החמישה המסוכמים** (65, 60, 53, 61, 57) משתמשים במספרים שמשמשים גם כקודי טופס אחרים — ראו האזהרה ב[נספח ב׳](91-appendix-output-codes.md) על שני מרחבי הקודים.
- **הרישום קורה לפני המנועים.** לכן הוא חלק מ־`RESHUMA` שהמנוע הנפרד שומר ([847](847-hishnif-shahar.md) (א)), ונשאר בפלט בכל מסלול.

## מה יישבר אם תשנו

- **שדה רכוש חדש** לא יופיע ביומן עד שיתווסף כאן בלוק.
- **שינוי בייחוס** ([836](836-hachanot-maslulim.md)) משנה גם את היומן — המערכת הקוראת רואה את הסכומים אחרי הייחוס, לא כפי שדווחו.
- **גבול המערך `KHD` / `SHD`.** הפסקה יכולה להוסיף 54 שורות בבת אחת. ראו [861](861-hach-lhd.md) על הגבול.
- **העברת `HACH-LHD-CHUL`** ממקומה (או הכנסת פסקה בין `HACH-LHD` לבינה) לא תשבור כלום כל עוד אין `THRU` — אבל כדאי לבדוק לפני.

## קישורים

[HACH-LHD](861-hach-lhd.md) · [TEINA-CHUL](814-teina-chul.md) · [HEM-HACHANOT](835-hem-hachanot.md) (`NEXT-HACHANOT-HISHUV`) · [836](836-hachanot-maslulim.md) · [837](837-hibur-rechush.md) · [נספח ב׳](91-appendix-output-codes.md) · *[מדריך שינוי](73-change-guide.md)*.

<!-- nav:start -->

---

**הקודם:** [BHORADAT-NIK / IHORADAT-NIK — מי סופג את הניכויים](866-bhoradat-nik.md) · [תוכן העניינים](../README.md#תוכן-העניינים) · **הבא:** [שגרות הסיכום — SICUM-MAS, SIKUMMAS, MASHON-TELEM ועוד](868-sikum-mas.md)

<!-- nav:end -->
