---
title: HISHMESH-SHAHAR — המנוע המאוחד
level: רמה 4 · פסקה · מנועים
group: רמה 4 — פסקאות
order: 848
---

# `HISHMESH-SHAHAR` — המנוע המאוחד: שני בני הזוג כנישום אחד

> **📍 מיקום בקוד**
> `HISHMESH-SHAHAR`: שורות **9660–11583**. נקודות ציון: `ZIKM-38B` (9737, בדיקת "בן/בת זוג קטן/ה"), איחוד השדות (9847–9939), `HISHM-38B` (9945), שכבות ו־`MASROUT` (9980–10167), זיכויים (10170–10937), פירוק האיחוד (10947–11014), הנחה (11043–11099), קנס ויסף (11111–11140), `HAFHET-3` (11370), סיכום (11391–11580).
> מגיעים בשתי דרכים: ישירות מ־[EX-SIKUMHACH](840-ex-sikumhach.md) (סוג 2 או 7 — מאוחד חובה), או בסוף [המנוע הנפרד](847-hishnif-shahar.md) (כדי להשוות).

## התפקיד — מה היא עושה ולמה

בחישוב מאוחד, ההכנסות של שני בני הזוג מחושבות **יחד**, כנישום אחד. הקוד עושה זאת בצורה ישירה: הוא **מוסיף את שדות בן/בת הזוג לשדות הרשום** (`ADD IHACHAVODA TO BHACHAVODA` וכו׳), ואז מריץ עותק של מנוע היחיד על השדות המאוחדים.

שני דברים מבדילים את התוצאה מהחישוב הנפרד:

1. **מדרגות נמוכות אחת לשניהם.** ההנחה על הכנסה מעבודה ([845](845-hishuv-hanacha.md)) ניתנת פעם אחת, על ההכנסה מעבודה של **שניהם יחד**, עד 178,080. בנפרד — כל אחד מקבל עד 178,080.
2. **"בן/בת זוג קטן/ה" — סעיף 38(ב).** אם הכנסת בן/בת הזוג קטנה מחמש פעמים שווי הזיכויים שלו/ה, ההכנסה, הניכויים והזיכויים שלו/ה לא נכנסים לחישוב המאוחד כלל (ההערה בשורה 10183: `ZIKUI SEIF 38(B) * 5`).

## איפה זה יושב בתמונה הגדולה

```mermaid
graph TD
  A1["EX-SIKUMHACH · 2/7"] --> H["HISHMESH-SHAHAR · איפוס · שחזור פנסיה וביטוח לאומי"]
  A2["847 · אחרי הנפרד"] --> H
  H --> D["ניכויים של הרשום · -2 / -M"]
  D --> Q{"ZIKM-38B · הכנסת בן/בת הזוג ≤ 5 × זיכויים?"}
  Q -->|"כן · SW-HACHKATAN-ISHA = 1"| S["רק הכנסות בשיעור קבוע שלו/ה מתווספות"]
  Q -->|"לא"| W["ניכויי בן/בת הזוג · ואז ADD I… TO B…"]
  S --> L["HISHM-38B · שכבות · MASROUT · MISUI-HON (SW-NIFRAD = 0)"]
  W --> L
  L --> Z["זיכויים לשניהם · ZIK…-2"]
  Z --> U["פירוק האיחוד · SUBTRACT I… FROM B…"]
  U --> HN["הנחה אחת לשניהם · גיל 60 לפי גיל הרשום"]
  HN --> K["קנס · יסף (תקרה אחת) · HAFHET-3 · BMAS · SACHMAS"]
  K --> C{"סוג 2/7?"}
  C -->|"כן"| HAC["HACOL"]
  C -->|"לא"| CMP["849 · השוואה לנפרד"]
```

## מה נכנס ומה יוצא

- **נכנס:** כל שדות `B…` ו־`I…`; אם בא אחרי הנפרד — `RESHUMA` כבר הוחזרה למצב שלפני הנפרד, ו־`FMESH-AFTER-NIF` = 1 ([847](847-hishnif-shahar.md) (ד)).
- **יוצא:** `BMAS` (המס המאוחד לפני זיכוי מס זר), `SACHMAS`, `MHBAS`, `BYESEF`, `SW-HACHKATAN-ISHA`; היומן (קודים 600 + n). שדות ה־`B…` **משתנים בדרך** ומוחזרים רק בחלקם — ראו (ה).

## הקוד, מוסבר

**(א) פתיחה — ניקוי ושחזור.**

`📄 SHSHAZ22-Karin.TXT · שורה 9663`

```cobol
MOVE 0 TO S-WORK-10 BTOTZIK-NEK ITOTZIK-NEK.
MOVE 0 TO NIKMAV NIKWIFMON.
MOVE E-FBPENSIA TO FBPENSIA.       MOVE E-BAMIT-AZMAI TO BAMIT-AZMAI.
MOVE E-FIPENSIA TO FIPENSIA.       MOVE E-IAMIT-AZMAI TO IAMIT-AZMAI.
MOVE EZ-BLEUMI TO BLEUMI.          MOVE EZ-ILEUMI TO ILEUMI.          ← לפני הכפלה ב־52%
PERFORM GEMYAHID THRU GEMYAHIDSF.
```

ביטוח לאומי חייב לחזור לערך המקורי: `GIVELEUMIB` כופלת את `BLEUMI` ב־52% **במקום** ([841](841-hishyahid-shahar.md)), ובלי השחזור הוא היה מוכפל פעמיים. הניכויים המוגבלים (`NIKOIL116`, `BMOP05`) לא צריכים שחזור — הם בתוך `RESHUMA`, וממילא הגבלה שנייה לאותה תקרה לא משנה אותם.

**(ב) בדיקת סעיף 38(ב) — `ZIKM-38B`.**

`📄 SHSHAZ22-Karin.TXT · שורה 9739`

```cobol
IF SW-YELADIM-HAZAKA = 0  COMPUTE AVODA-GV ROUNDED = NEKWWIFE * NEKUDA       ← 1.5 נקודות
ELSE                      COMPUTE AVODA-GV ROUNDED = NEKWEM * NEKUDA.        ← 1.75 נקודות
COMPUTE AVODA-GV ROUNDED = AVODA-GV + (נקודות עולה של בן/בת הזוג).
COMPUTE AVODA-GV ROUNDED = AVODA-GV + NEKUDA * 3.                            ← ועוד רבע נקודה
COMPUTE AVODA-GV-P5 ROUNDED = AVODA-GV * 5.
COMPUTE ITOTINCOME-38B = ITOTINCOME + SACH-INF-BENZUG + SACH-REALI-PARUS-BZ.
IF AVODA-GV-P5 < ITOTINCOME-38B   NEXT SENTENCE
ELSE  MOVE 0 TO NIKWIFMON IZIKA IZIKB IGEMEL ILEUMI ITOTHMNIK FIPENSIA IZIKB-240 …
      ADD HACHDIRA344 … MILUIM-360 TO BTOTINCOME            ← רק ההכנסות בשיעור קבוע
      COMPUTE BTOTHMNIK = BTOTINCOME - NIKMAV
      MOVE 1 TO SW-HACHKATAN-ISHA
      GO TO HISHM-38B.
```

כש־`SW-HACHKATAN-ISHA` = 1: ההכנסה הרגילה של בן/בת הזוג **לא נכנסת** לחישוב המאוחד; הניכויים שלו/ה מאופסים; הזיכויים שלו/ה לא ניתנים (כל זיכויי בן/בת הזוג בהמשך מותנים ב־`AVODA-GV-P5 < ITOTINCOME`); והנספחים שלו/ה מדולגים גם בשכבות (שורה 9996) וגם ב־`MISUI-HON` (שורה 13761).

**(ג) האיחוד.** כשבן/בת הזוג לא "קטן/ה": ניכויי בן/בת הזוג (`NIKWIFE-SHA-1` … `NIKWIFE-SHASF-1`), ואז:

`📄 SHSHAZ22-Karin.TXT · שורה 9839`

```cobol
IF ITOTINCOME > NIKWIFMON  NEXT SENTENCE  ELSE  MOVE ITOTINCOME TO NIKWIFMON.
COMPUTE BTOTHMNIK = BTOTINCOME + ITOTINCOME - NIKMAV - NIKWIFMON.
ADD IGEMEL TO BGEMEL.   ADD IHACHAVODA TO BHACHAVODA.   ADD ITOTINCOME TO BTOTINCOME.
…  כ־60 שורות ADD I… TO B…: שכר, ריבית, דיבידנד, פטנט, צוברי רווח הון …
```

מכאן והלאה הקוד עובד **על שדות `B…` בלבד** — כמו מנוע היחיד. ב־`HISHM-38B` נוספות לרשום גם שש ההכנסות בשיעור קבוע של בן/בת הזוג (344 → 222, 345 → 225, 346 → 227, 347 → 335, 338 → 329, 360 → 115).

**(ד) שכבות, מס וזיכויים.** כמו [842](842-bef-b-sha.md)–[844](844-zik-family.md), עם `SW-NIFRAD = 0`: כל הנספחים נכנסים לשכבות לפי מספרם (חוץ מאלה של בן/בת זוג "קטן/ה"). `MASROUT` רצה פעם אחת על ההכנסה המאוחדת. בזיכויים יש כמה שגרות של המאוחד בלבד: `ZIKISHA-1` (נקודה לרשום כשאחד מבני הזוג בגיל פרישה או נכה 100%), `ZIKOVEDET` (1.5 או 1.75 נקודות לבן/בת זוג עובד/ת), `ZIKOZERET`, ורבע נקודה לבן/בת הזוג (`ITOSHAV`, שורה 10186).

**(ה) פירוק האיחוד.** אחרי הזיכויים, `SUBTRACT I… FROM B…` מחזיר את רוב השדות (שורות 10947–11014), ושש ההכנסות בשיעור קבוע מוחזרות רק בסוף (11559–11564). מכאן הקוד כבר כותב `B… + I…` במפורש — למשל בקנס (11111) וביסף (11127).

- **שני תנאים קצת שונים.** האיחוד מדולג כש־`AVODA-GV-P5 ≥ ITOTINCOME-38B`; הפירוק רץ כש־`AVODA-GV-P5 < ITOTINCOME` (בלי רווחי ההון). אם `ITOTINCOME ≤ AVODA-GV-P5 < ITOTINCOME-38B`, היה איחוד ולא יהיה פירוק. (נמצא בקריאת הקוד; לא נבדק בריצה.) · רשום גם ב־[ממצאים](76-findings.md) (מ4).
- **קוד 313 מוחזר זמנית.** הפירוק מוריד את `HACMUG35-313` מ־`BHACHMUGBAL` (שורה 10980), ושורה 11521 מוסיפה אותו בחזרה רק לזמן `BTIPUL-053-ZIK` — אין ספירה כפולה.

**(ו) הנחה, גיל 60, קנס ויסף — לשניהם יחד.**

- **הנחה:** `W-MSMUGBAL` = הכנסה מעבודה של **שניהם**, עד `TIKRAHAN20` — קריאה אחת ל־`HISHUV-HANACHA` (11092). (בבן/בת זוג "קטן/ה" — של הרשום בלבד.)
- **גיל 60:** לפי `YEARB` (גיל הרשום) בלבד, `SW-GIL60-BI = 3`.
- **מס יסף:** `BTOTYESEF` מצרף את שני בני הזוג, מול `TIKRAT-YESEF` **אחת** (11127–11135). בנפרד — לכל אחד תקרה משלו.

**(ז) סיום.** `HAFHET-3`, `MASHON-TELEM`, `SIKUMMAS` → `BMAS`; מס קבוע אחרי זיכויים; `SACHMAS = BMAS − ZIKCHUL` (ענף `MHS-KIZUZ-MHS` לא פעיל, כמו ב־[847](847-hishnif-shahar.md)). ואז:

```cobol
IF EZ-HISHUV = (2 OR 7)   GO TO HACOL.        ← מאוחד חובה: אין השוואה
…                                              ← אחרת: ההשוואה (849)
```

## מה יישבר אם תשנו

- **השדות של הרשום הם שדות עבודה של המאוחד.** קוד שיקרא `BHACHAVODA` (או כל שדה מאוחד) בין שורה 9847 לשורה 10947 יראה את הסכום של שניהם. שדה חדש של בן/בת הזוג צריך שורת `ADD` באיחוד **ושורת `SUBTRACT`** בפירוק.
- **תנאי 38(ב)** מופיע בעשרות מקומות (44 שורות בקוד) (`AVODA-GV-P5 < ITOTINCOME`, `SW-HACHKATAN-ISHA`). שינוי בכלל = שינוי בכולם.
- **הנחה אחת ויסף אחד לזוג** — זו הסיבה העיקרית שהחישוב הנפרד זול יותר כשלשניהם יש הכנסה מעבודה. שינוי באחד מהם משנה את תוצאת ההשוואה.
- **`EZ-BLEUMI` / `EZ-ILEUMI` ו־`E-…`** — כל ניכוי חדש ש"משנה את עצמו" (כמו הכפלה ב־52%) ונמצא מחוץ ל־`RESHUMA` צריך ערך מקורי ושחזור כאן.
- **קוד 140 / 240** — במסלול אחרי הנפרד הם מאופסים ([847](847-hishnif-shahar.md) (ה)); במסלול הישיר לא.

## קישורים

[EX-SIKUMHACH](840-ex-sikumhach.md) · [HISHNIF-SHAHAR](847-hishnif-shahar.md) (מה קודם) · [ההשוואה](849-hashvaa.md) (מה אחר כך) · [מנוע היחיד: 841](841-hishyahid-shahar.md) · [842](842-bef-b-sha.md) · [844](844-zik-family.md) · [845](845-hishuv-hanacha.md) · [846](846-matan-knasot.md) · [הכנות המסלול](836-hachanot-maslulim.md) (`HACHANOT-MEUHAD`) · [חלק 5 §4](25-separate-joint-engines.md#4-מנוע-החישוב-המאוחד--hishmesh-shahar) · *[מדריך שינוי](73-change-guide.md)*.

<!-- nav:start -->

---

**הקודם:** [HISHNIF-SHAHAR — המנוע הנפרד (שני מעברים)](847-hishnif-shahar.md) · [תוכן העניינים](../README.md#תוכן-העניינים) · **הבא:** [ההשוואה נפרד / מאוחד — איזו שומה נשמרת](849-hashvaa.md)

<!-- nav:end -->
