---
title: EX-SIKUMHACH — ניתוב למנוע החישוב
level: רמה 4 · פסקה · מנועים
group: רמה 4 — פסקאות
order: 840
---

# `EX-SIKUMHACH` — ניתוב למנוע החישוב

> **📍 מיקום בקוד**
> `EX-SIKUMHACH`: שורות **4692–4714**. היא התווית שבסוף [EZ-RIKUZHON](832-ez-rikuzhon.md), ולכן מגיעים אליה בנפילה ישירה אחרי שלב ההכנות.
> ארבעה יעדים: `HISHYAHID-SHAHAR` (4718), `HISHNIF-SHAHAR` (7006), `HISHMESH-SHAHAR` (9660), `HUZHISH` (11614).

## התפקיד — מה היא עושה ולמה

כאן מוחלט **איזה מנוע יחשב את המס**. אין כאן חישוב — רק שבעה משפטי `IF` עם `GO TO`, שנבדקים לפי הסדר. הראשון שמתקיים קובע את המנוע.

ההחלטה נשענת על ארבעה נתונים:

1. **`EZ-HISHUV`** — סוג החישוב, **כפי שהוא אחרי ההכנות**. [HEM-HACHANOT](835-hem-hachanot.md) עשויה לשנות אותו (2→1, 7→6), כך שהוא לא תמיד הסוג שהגיע בקלט.
2. **`FWIFE`** — יש לבן/בת הזוג הכנסה (נדלק ב־`R21`, קוד 021).
3. **`SW-IKIBUZ`** — הכנסה חייבת של בן/בת הזוג מועברת לקיבוץ (נדלק ב־`R370`, קוד 370).
4. **`NEMANUT`** — ארבע ספרות מתוך **מספר התיק** (`IN-TIK`, ספרות 2–5). הערך 5020 מסמן תיק נאמנות.

## איפה זה יושב בתמונה הגדולה

```mermaid
graph TD
  EZ["EZ-RIKUZHON · סוף ההכנות"] --> R["EX-SIKUMHACH"]
  R -->|"1 או 3 · NEMANUT = 5020"| HUZ1["HUZHISH · SW-NEMANUT = 1"]
  R -->|"2 או 7"| MESH["HISHMESH-SHAHAR · מאוחד"]
  R -->|"1/6/9 · FWIFE > 0"| NIF["HISHNIF-SHAHAR · נפרד"]
  R -->|"1/6/9 · SW-IKIBUZ > 0"| NIF
  R -->|"1/6/9 · FWIFE = 0"| YAH["HISHYAHID-SHAHAR · יחיד"]
  R -->|"3 או 8"| HUZ["HUZHISH · תושב חוץ"]
  R -->|"כל ערך אחר"| STOP{"MAKOR"}
  STOP -->|"BATC / INTR"| AB["CBABEND · עצירה"]
  STOP -->|"אחר"| RET["EXEC CICS RETURN · חזרה בלי חישוב"]
  YAH --> HAC["HACOL · סיום"]
  NIF --> HAC
  MESH --> HAC
  HUZ --> HAC
  HUZ1 --> HAC
```

## מה נכנס ומה יוצא

- **נכנס:** `EZ-HISHUV` ([835](835-hem-hachanot.md)), `FWIFE` ([טעינה](813-rnnn-handlers.md)), `SW-IKIBUZ`, `NEMANUT` (חלק מ־`IN-TIK` ב־`DFHCOMMAREA`, שורה 2091), `MAKOR`.
- **יוצא:** קפיצה (`GO TO`) לאחד המנועים. השדה היחיד שנכתב הוא `SW-NEMANUT` (= 1 במסלול הנאמנות).

## הקוד, מוסבר

`📄 SHSHAZ22-Karin.TXT · שורה 4699`

```cobol
IF (EZ-HISHUV = 1 OR 3) AND (NEMANUT = 5020)          ← נאמנות: נבדק ראשון
    MOVE 1 TO SW-NEMANUT
    GO TO HUZHISH.
IF EZ-HISHUV = 2 OR 7          GO TO HISHMESH-SHAHAR.
IF EZ-HISHUV = (1 OR 6 OR 9) AND FWIFE > 0      GO TO HISHNIF-SHAHAR.
IF EZ-HISHUV = (1 OR 6 OR 9) AND SW-IKIBUZ > 0  GO TO HISHNIF-SHAHAR.
IF EZ-HISHUV = (1 OR 6 OR 9) AND FWIFE = 0      GO TO HISHYAHID-SHAHAR.
IF EZ-HISHUV = 3 OR 8          GO TO HUZHISH.
IF MAKOR = 'BATC' OR 'INTR'
    DISPLAY 'ATTENTION! HISHUV IS LACKING!' … CALL 'CBABEND' GOBACK
ELSE  EXEC CICS RETURN END-EXEC.
```

| `EZ-HISHUV` | תנאי נוסף | מנוע |
|---|---|---|
| 1 או 3 | `NEMANUT = 5020` | `HUZHISH`, עם `SW-NEMANUT = 1` |
| 2 או 7 | — | `HISHMESH-SHAHAR` (מאוחד) |
| 1, 6 או 9 | `FWIFE > 0` | `HISHNIF-SHAHAR` (נפרד, ואחריו מאוחד והשוואה) |
| 1, 6 או 9 | `SW-IKIBUZ > 0` (גם בלי הכנסה לבן/בת הזוג) | `HISHNIF-SHAHAR` |
| 1, 6 או 9 | `FWIFE = 0` | `HISHYAHID-SHAHAR` (יחיד) |
| 3 או 8 | — | `HUZHISH` (תושב חוץ) |
| כל ערך אחר | — | batch / `INTR`: הודעה ועצירה; אחרת: `EXEC CICS RETURN` |

שלוש נקודות שקל לפספס:

- **הסדר קובע.** בדיקת הנאמנות באה לפני הכול, ולכן תיק מסוג 1 עם `NEMANUT = 5020` לא יגיע לעולם למנוע היחיד או הנפרד — גם אם יש לבן/בת הזוג הכנסה.
- **`SW-IKIBUZ` שולח לנפרד גם בלי `FWIFE`.** כשהכנסת בן/בת הזוג מועברת לקיבוץ, החישוב הוא נפרד — המנוע הנפרד מטפל בבן/בת הזוג במסלול הקיבוץ (שיעור 47% אחיד ב־[MASROUT](843-masrout.md)).
- **מה `SW-NEMANUT` משנה בהמשך.** ב־[MISUI-HON](822-misui-hon.md) (שורה 13774) רווח ההון הריאלי ממוסה בשיעור המרבי `MASMERAVI` (47%), ובשגרות זיכוי המס הזר (שורות 16848, 17085, 17502) התקרות מחושבות לפי אותו שיעור. בקוד אין הסבר מה התיק "5020" מייצג מעבר לכך; [חלק 6](26-foreign-finalisation.md) מתאר אותו כנאמנות.

**הערה על השם:** התווית נקראת `EX-…`, כמו תווית יציאה של `PERFORM … THRU`. אבל אין בקוד שום `PERFORM` שמסתיים בה — מגיעים אליה רק **בנפילה** מ־[EZ-RIKUZHON](832-ez-rikuzhon.md). בפועל זו נקודת הניתוב, לא יציאה. הוספת `EXIT` כאן תשבור את כל התוכנית.

## מה יישבר אם תשנו

- **סוג חישוב חדש** צריך שורה כאן — אחרת הוא נופל לעצירה (batch) או לחזרה שקטה בלי חישוב (מקוון).
- **שינוי הסדר** של שבעת המשפטים משנה את הניתוב: למשל, הקדמת בדיקת `FWIFE` לפני הנאמנות תשלח תיקי נאמנות למנוע הנפרד.
- **`EZ-HISHUV` כבר שונה בהכנות.** מי שמשנה את [HEM-HACHANOT](835-hem-hachanot.md) משנה גם את הניתוב כאן.
- **שני קריטריונים ל"יש לבן/בת הזוג הכנסה".** ההכנות בוחרות הכנה של יחיד לפי `ITOTINCOME = 0` ([835](835-hem-hachanot.md) (ד)), אבל כאן הניתוב למנוע היחיד הוא לפי `FWIFE` (קוד 021). אם השניים לא מסכימים — למשל לבן/בת הזוג יש נספח רווח הון אבל אין קוד 021 — התיק יוכן כנפרד אבל יחושב במנוע היחיד, שלא מסנן נספחים לפי בעלות ([842](842-bef-b-sha.md)). לא בדקנו אם מצב כזה אפשרי בקלט אמיתי.
- **`NEMANUT` הוא חלק ממספר התיק,** לא שדה קלט עצמאי. שינוי במבנה `IN-TIK` (שורות 2088–2092) משנה את הזיהוי.
- **`SW-NEMANUT` נדלק רק כאן ולא מכובה בשום מקום.** הוא חלק מהקבוצה `FLAGS-06` (שורה 1053), ש־[KLIT-I1](811-klit-i1.md) מאפסת בתחילת כל קריאה. מי שמוציא אותו מהקבוצה צריך לאפס אותו במקום אחר.

## קישורים

[EZ-RIKUZHON](832-ez-rikuzhon.md) (מאיפה מגיעים) · [HEM-HACHANOT](835-hem-hachanot.md) (איך נקבע `EZ-HISHUV`) · [HISHYAHID-SHAHAR](841-hishyahid-shahar.md) (מנוע היחיד) · [חלק 5](25-separate-joint-engines.md) (נפרד ומאוחד) · [HUZHISH](850-huzhish.md) (מנוע תושב החוץ והנאמנות) · [חלק 6](26-foreign-finalisation.md) (תושב חוץ וסיום) · *[מדריך שינוי](73-change-guide.md)*.

<!-- nav:start -->

---

**הקודם:** [HISHUV-PTORIM — פטורים על ריבית מפקדונות](838-hishuv-ptorim.md) · [תוכן העניינים](../README.md#תוכן-העניינים) · **הבא:** [HISHYAHID-SHAHAR — כניסה למנוע היחיד וניכויים](841-hishyahid-shahar.md)

<!-- nav:end -->
