---
title: HEM-HACHANOT — ריכוז הכנסות ובחירת מסלול ההכנה
level: רמה 4 · פסקה · הכנות
group: רמה 4 — פסקאות
order: 835
---

# `HEM-HACHANOT` + `NEXT-HACHANOT-HISHUV` — ריכוז הכנסות ובחירת מסלול ההכנה

> **📍 מיקום בקוד**
> `HEM-HACHANOT`: שורות **14670–14795** · נכנסים אליה **בנפילה** מ־[HISH-KERENH](834-hish-kerenh.md), בתוך `PERFORM HACHANOT-HISHUV THRU EX-HACHANOT-HISHUV`.
> `NEXT-HACHANOT-HISHUV`: שורות **14796–14799** · מגיעים אליה ב־`GO TO` (שלוש פעמים) או בנפילה; היא האחרונה לפני `EX-HACHANOT-HISHUV` (שורה 14800).
> קוראת ל־[HACHANOT-YAHID / -NIFRAD / -MEUHAD](836-hachanot-maslulim.md) ול־`HACH-LHD-RECHUSH`.

## התפקיד — מה היא עושה ולמה

אחרי שהניכויים ([אובדן כושר](833-hish-ovdan-kosher.md), [קרן השתלמות](834-hish-kerenh.md)) הפחיתו את ההכנסות, התוכנית צריכה להחליט **איך** להכין את התיק לחישוב: כיחיד, כנפרד (שני חישובים) או כמאוחד. ההחלטה תלויה בסוג החישוב שהגיע בכותרת (`IN-HISHUV`) ובשאלה אם לבן/בת הזוג יש הכנסה בכלל.

לכן `HEM-HACHANOT` עושה שלושה דברים:

1. **מחשבת סכומים** — ההכנסה הכוללת של בן/בת הזוג (`ITOTINCOME`, גרסה מלאה), ההכנסה **מרכוש** של כל צד (`SIKUM-RECHUSH-RASHUM`, `-BENZUG`, `-MESHUT`), וההכנסה **מיגיעה אישית** של כל אחד (`SIKUM-HACHISHI-RASHUM`, `-BENZUG`).
2. **בוחרת מסלול הכנה** — יחיד, מאוחד או נפרד — ומריצה את ההכנה המתאימה.
3. **מסיימת** (`NEXT-HACHANOT-HISHUV`) — תיקון קטן לסכום הרכוש של בן/בת הזוג, ורישום כל הכנסות הרכוש ביומן הפלט.

## איפה זה יושב בתמונה הגדולה

```mermaid
graph TD
  KH["HISH-KERENH · נפילה"] --> HH["HEM-HACHANOT · סכומים"]
  HH --> Q1{"(IN-HISHUV 1/6/9 ולבן/בת הזוג אין הכנסה) או IN-HISHUV 3/8?"}
  Q1 -->|"כן"| Y["HACHANOT-YAHID"]
  Q1 -->|"לא"| Q2{"IN-HISHUV = 2 או 7 · מאוחד?"}
  Q2 -->|"כן"| M["HACHANOT-MEUHAD"]
  M --> Q3{"SW-NIFRAD = 1?"}
  Q3 -->|"לא"| NX
  Q3 -->|"כן · 2→1, 7→6"| N["HACHANOT-NIFRAD"]
  Q2 -->|"לא"| N
  Y --> NX["NEXT-HACHANOT-HISHUV · HACH-LHD-RECHUSH"]
  N --> NX
  NX --> EZ["EX-HACHANOT-HISHUV · חזרה ל־EZ-RIKUZHON"]
```

## מה נכנס ומה יוצא

- **נכנס:** `IN-HISHUV`; כל שדות ההכנסה מיגיעה אישית (`B…`/`I…`, אחרי הניכויים); שדות ההכנסה מרכוש בשלוש משפחות קודים (ראו (ב)); צוברי רווח ההון מ־[SIKUM-REVAHON](831-sikum-revahon.md); `BNISPACHIM`, `MAKOR-254`, `MAKOR-354` (קודים 054, 254, 354).
- **יוצא:** `EZ-HISHUV` (סוג החישוב שישמש את הניתוב למנוע); `ITOTINCOME`; `SIKUM-RECHUSH-…`, `SIKUM-HACHISHI-…`; `MAKOR-154`; שדות ההכנסה אחרי ההכנה; ושורות ביומן.

## הקוד, מוסבר

**(א) סוג החישוב — עותק עבודה.** `MOVE IN-HISHUV TO EZ-HISHUV` (שורה 14671). מכאן והלאה ההחלטות נשענות על `EZ-HISHUV`, וההכנה יכולה לשנות אותו (ראו (ד)). [EZ-RIKUZHON](832-ez-rikuzhon.md) מעתיקה אותו בסוף ל־`HISHUV`.

**(ב) שלוש משפחות של קודי רכוש.** ההכנסות מרכוש (שכירות, ריבית, דיבידנד, רווחי הון ועוד) מגיעות בשלוש משפחות קודים, וכאן נבנה סכום לכל משפחה:

| משפחה | דוגמאות | סכום |
|---|---|---|
| **2xx** — של הרשום | `HACBAIT-201`, `HACRIB-203`, `HACDIV-211`, `SACH-REALI-RASHUM` | `SIKUM-RECHUSH-RASHUM` |
| **3xx** — של בן/בת הזוג | `HACBAIT-301`, `HACRIB-303`, `IDIVID-311`, `SACH-REALI-BENZUG` | `SIKUM-RECHUSH-BENZUG` |
| **0xx / 1xx** — "משותף" | `EZ-NEHES059`, `EZ-RIBIT167`, `BMAFT`, `BDIVIDEND`, `SACH-REALI-MESHUT` | `SIKUM-RECHUSH-MESHUT` |

משפחת ה־0xx/1xx היא גם **שדות העבודה של צד הרשום** שהמנועים קוראים. ההכנה של כל מסלול ([836](836-hachanot-maslulim.md)) מעבירה אליה את הכנסות הרכוש לפי הכללים, ומאפסת את שדות ה־2xx.

**(ג) מספר נספחים בתוך סכום כסף.**

`📄 SHSHAZ22-Karin.TXT · שורה 14672`

```cobol
COMPUTE MAKOR-154 = BNISPACHIM - MAKOR-254 - MAKOR-354.
…  SIKUM-RECHUSH-RASHUM = … + MAKOR-254 + …
…  SIKUM-RECHUSH-BENZUG = … + MAKOR-354 + …
…  SIKUM-RECHUSH-MESHUT = … + MAKOR-154 + …
…  ITOTINCOME           = … + MAKOR-354 + …
```

`BNISPACHIM` הוא **מספר** נספחי רווח ההון (קוד 054, `PIC 99`), ו־`MAKOR-254` / `MAKOR-354` הם גם הם מספרים קטנים (`PIC 99`) מקודים 254 / 354. `MAKOR-154` הוא ההפרש — כנראה מספר הנספחים המשותפים. שלושתם **מתווספים לסכומי ההכנסה**. נראה שזה "סימן נוכחות", כמו ב־[R64](813-rnnn-handlers.md): מי שהגיש נספח רווח הון ייחשב כבעל הכנסה מרכוש גם אם הרווח אפס — וכך, למשל, `ITOTINCOME` של בן/בת זוג עם נספח לא יהיה 0, והתיק לא יוכן כיחיד. זו הסקה מהקוד; לא מצאנו תיעוד. התוספת מוסרת בחזרה רק מ־`SIKUM-RECHUSH-BENZUG` (ב־`NEXT-HACHANOT-HISHUV`, ראו (ה)).

**(ד) בחירת מסלול.**

`📄 SHSHAZ22-Karin.TXT · שורה 14773`

```cobol
IF ( EZ-HISHUV = (1 OR 6 OR 9) AND ITOTINCOME = 0 ) OR ( EZ-HISHUV = 3 OR 8 )
    PERFORM HACHANOT-YAHID THRU EX-YAHID
    GO TO NEXT-HACHANOT-HISHUV.
IF IN-HISHUV = 2 OR 7
    PERFORM HACHANOT-MEUHAD THRU EX-HACHANOT-MEUHAD
    IF SW-NIFRAD = 0   GO TO NEXT-HACHANOT-HISHUV
    IF SW-NIFRAD = 1
        IF IN-HISHUV = 2  MOVE 1 TO EZ-HISHUV
        IF IN-HISHUV = 7  MOVE 6 TO EZ-HISHUV
        PERFORM HACHANOT-NIFRAD THRU EX-HACHANOT-NIFRAD
        GO TO NEXT-HACHANOT-HISHUV
ELSE
    PERFORM HACHANOT-NIFRAD THRU EX-HACHANOT-NIFRAD.
```

| מצב | מסלול ההכנה |
|---|---|
| יחיד / משפחתי (1, 6, 9) ולבן/בת הזוג **אין** הכנסה | יחיד |
| תושב חוץ (3, 8) | יחיד |
| מאוחד (2, 7) — ולבן/בת הזוג **אין** הכנסה מרכוש | מאוחד |
| מאוחד (2, 7) — ולבן/בת הזוג **יש** הכנסה מרכוש | מאוחד, ואחריו **נפרד**; `EZ-HISHUV` משתנה ל־1 / 6 |
| יחיד / משפחתי (1, 6, 9) ולבן/בת הזוג יש הכנסה | נפרד |

השורה הרביעית חשובה: תיק שהגיע כ**מאוחד** עלול לצאת מההכנות עם `EZ-HISHUV = 1` או `6`, ולכן הניתוב ב־`EX-SIKUMHACH` ([חלק 5](25-separate-joint-engines.md)) ישלח אותו למנוע אחר מזה שסוג החישוב המקורי מרמז עליו. מה ש־`HACHANOT-MEUHAD` עושה במקרה הזה — ב־[836](836-hachanot-maslulim.md).

**(ה) סיום — `NEXT-HACHANOT-HISHUV`.**

`📄 SHSHAZ22-Karin.TXT · שורה 14796`

```cobol
NEXT-HACHANOT-HISHUV.
    COMPUTE SIKUM-RECHUSH-BENZUG = SIKUM-RECHUSH-BENZUG - MAKOR-354.   ← מסיר את סימן הנוכחות
    PERFORM HACH-LHD-RECHUSH THRU EX-HACH-LHD-RECHUSH.                  ← רישום כל הכנסות הרכוש ביומן
```

`HACH-LHD-RECHUSH` (שורות 15156–15431) רושמת ביומן כל שדה רכוש חיובי — **אחרי** שההכנה העבירה אותו לצד הנכון — תחת קוד הקלט שלו (59, 159, 167, 301 …). פירוט: [HACH-LHD-RECHUSH](867-hach-lhd-rechush.md).

## מה יישבר אם תשנו

- **`ITOTINCOME` מחושב פעמיים.** כאן — גרסה מלאה (48 רכיבים), שמשמשת **רק** את החלטת המסלול; ב־[EZ-RIKUZHON](832-ez-rikuzhon.md) — גרסה קצרה, שמשמשת את ההמשך. מקור הכנסה חדש לבן/בת הזוג צריך להיכנס לשתיהן, אחרת ההחלטה וההמשך יראו הכנסה שונה.
- **מקור רכוש חדש** צריך להיכנס לסכום המשפחה שלו כאן **וגם** לשגרות ההעברה ב־[837](837-hibur-rechush.md).
- **`MAKOR-154/254/354`** — אם מסירים את התוספת מהסכומים, בני זוג שיש להם נספח עם רווח אפס עלולים לעבור למסלול יחיד. אם מוסיפים אותה במקום נוסף, צריך גם להסיר אותה בסוף.
- **`EZ-HISHUV` משתנה כאן.** כל שינוי בתנאים של (ד) משנה גם את המנוע שירוץ.
- **הנפילה** — `NEXT-HACHANOT-HISHUV` היא גם יעד `GO TO` וגם המשך טבעי של ה־`ELSE`. אל תוסיפו קוד בין `ELSE PERFORM HACHANOT-NIFRAD …` לבין התווית.

## קישורים

[חלק 3 §5–6](23-preparation.md#5-ריכוז-הכנסות-והפרדת-יגיעה-אישית-מרכוש--hem-hachanot) (הסיפור) · [מסלולי ההכנה](836-hachanot-maslulim.md) · [שגרות ההעברה](837-hibur-rechush.md) · [EZ-RIKUZHON](832-ez-rikuzhon.md) (מי מריץ, ומה אחרי) · [חלק 5](25-separate-joint-engines.md) (הניתוב למנוע).

<!-- nav:start -->

---

**הקודם:** [HISH-KERENH — ניכוי הפקדה לקרן השתלמות לעצמאי](834-hish-kerenh.md) · [תוכן העניינים](../README.md#תוכן-העניינים) · **הבא:** [HACHANOT-YAHID / NIFRAD / MEUHAD — שלוש הכנות המסלול](836-hachanot-maslulim.md)

<!-- nav:end -->
