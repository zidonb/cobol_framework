---
title: HACOL — בסיס המקדמות והכנת הפלט
level: רמה 4 · פסקה · סיום
group: רמה 4 — פסקאות
order: 852
---

# `HACOL` — בסיס המקדמות והכנת הפלט

> **📍 מיקום בקוד**
> `HACOL`: שורות **12070–12190**. בסוף נופלים ל־[KTIVA](853-ktiva.md) (12191).
> מגיעים ב־`GO TO HACOL` מכל המנועים: יחיד ותושב חוץ (7000), מאוחד־חובה (11585), אחרי ההשוואה (11603, 11609) — וגם מקיצור הדרך של `IN-HANMAKA` 95/68 ([830](830-sikumhach-shahar.md)).

## התפקיד — מה היא עושה ולמה

המס כבר חושב. `HACOL` עושה שני דברים אחרונים:

1. **בסיס המקדמות** (`BSISHAG`) — הסכום שלפיו ייקבעו המקדמות של השנה הבאה. היא מתחילה מ־`MHBAS` שהמנועים בנו (בעיקר המס על ההכנסה הרגילה), ומתאימה אותו.
2. **סידור שדות לפלט** — כמה שדות מקבלים את הצורה שהמערכת הקוראת מצפה לה. בטופס מקוצר (137) — כל תוצאות המס מאופסות.

## איפה זה יושב בתמונה הגדולה

```mermaid
graph TD
  E["כל המנועים · GO TO HACOL"] --> M1["MHBAS − מס שנוכה במקור (042)"]
  M1 --> M2["+ 45% מניכויי עידוד (116, 117, 118, 119, 164)"]
  M2 --> M3["+ 3% יסף על ההכנסה הרגילה מעל 663,240"]
  M3 --> M4["− חלק יחסי של מענקי קורונה · YACHAS"]
  M4 --> B["BSISHAG = MHBAS · + 35% × (279 − 079)"]
  B --> F["שדות לפלט · BTOTINCOME-1 · 137 → אפס"]
  F --> K["KTIVA · 853"]
```

## מה נכנס ומה יוצא

- **נכנס:** `MHBAS` (מ־`SIKBAS-SHA` במנועים, [846](846-matan-knasot.md) (ו)); `MHNIKAV` (קוד 042 — מס שנוכה במקור); `NIKOIL116`/`NIKOIL117`, `NIKFILM118`/`NIKFILM119`, `EZ-MNAHEL164`; `BTOTRAGILY`/`ITOTRAGILY`, `BTOTNIK`/`ITOTNIK`; `HISHUV`; שדות מענקי הקורונה (`BCOR-SHLITA`, `BCOR-IDUD`, `BCOR-ATZMAI` ומקביליהם ל־`I`); `HEFISKI279` (279), `HEFSEDM-A` (079); `TOFES-MEKUZAR`.
- **יוצא:** `BSISHAG`, `SIBA-LEHAGDALA`, `BTOTINCOME-1` / `ITOTINCOME-1`; ב־137 — אפס ב־`BMAS`, `IMAS`, `SACHMAS`, `BSISHAG`, `MHBAS` ושדות הזיכוי.

## הקוד, מוסבר

**(א) מס שנוכה ועידוד.**

`📄 SHSHAZ22-Karin.TXT · שורה 12071`

```cobol
COMPUTE MHBAS ROUNDED = MHBAS - MHNIKAV.                          ← פחות מה שכבר נוכה במקור
COMPUTE MHBAS ROUNDED = MHBAS +
        (NIKOIL116 + NIKOIL117 + NIKFILM118 + NIKFILM119 + EZ-MNAHEL164) * 0.45.
ADD BHACHMEHKAR TO BHACHAVODA.
ADD IHACHMEHKAR TO IHACHAVODA.
```

ניכויי העידוד (נפט, סרטים, קוד 164) הם הוצאה חד־פעמית; כדי שהמקדמות של השנה הבאה לא יהיו נמוכות מדי, 45% מהם מוחזרים לבסיס. שתי השורות האחרונות מצרפות את `BHACHMEHKAR` להכנסה מעבודה — **אחרי** שכל החישובים כבר נעשו, כנראה לצורך הפלט בלבד.

**(ב) מס יסף על הבסיס.** אם `HISHUV` הוא 2, 4, 7 או 9 (מאוחד — חובה או נבחר): 3% על `BTOTRAGILY + ITOTRAGILY − BTOTNIK − ITOTNIK` מעל `TIKRAT-YESEF` — תקרה אחת לזוג. אחרת: חישוב נפרד לכל אחד מבני הזוג, כל אחד מול התקרה שלו (שורות 12082–12113).

**(ג) מענקי קורונה.**

`📄 SHSHAZ22-Karin.TXT · שורה 12136`

```cobol
COMPUTE SACH-MAANAKIM = BCOR-SHLITA + BCOR-IDUD + BCOR-ATZMAI + ICOR-… .
COMPUTE YACHAS = SACH-MAANAKIM / (BTOTRAGILY + ITOTRAGILY).
COMPUTE MHBAS = MHBAS - (MHBAS * YACHAS).
```

המענקים הם הכנסה של שנה חריגה; הבסיס מוקטן לפי החלק שלהם בהכנסה הרגילה. גם כאן — לזוג יחד במאוחד, ולכל אחד בנפרד אחרת. לא מוקטן כש־`SW-NOBASIS-B` / `SW-NOBASIS-I` דולק (אין בסיס מס רגיל, [846](846-matan-knasot.md) (ו)).

**(ד) הבסיס הסופי והתאמה להפסד.**

`📄 SHSHAZ22-Karin.TXT · שורה 12167`

```cobol
MOVE MHBAS TO BSISHAG.
COMPUTE AVODA-GV = HEFISKI279 - HEFSEDM-A.
IF AVODA-GV > 0
    COMPUTE BSISHAG ROUNDED = BSISHAG + AVODA-GV * 0.35
    MOVE 1 TO SIBA-LEHAGDALA.
```

הפסד עסקי שקוזז השנה (קוד 279) ולא יחזור בשנה הבאה, פחות הפסדי השנה (079): 35% ממנו מוסף לבסיס, ו־`SIBA-LEHAGDALA` ("סיבה להגדלה") מסמן את זה בפלט.

**(ה) שדות לפלט.**

`📄 SHSHAZ22-Karin.TXT · שורה 12174`

```cobol
MOVE FIL19 TO EZ-FIL19.   COMPUTE EZ-FIL19 = EZ-FIL19 * 100.
COMPUTE SUGTIKH = SUGTIKH + EZ-FIL19.                         ← לא עושה כלום: FIL19 תמיד 0
COMPUTE BTOTINCOME = BTOTINCOME + SACH-INF-MESHUT.   MOVE BTOTINCOME TO BTOTINCOME-1.
COMPUTE ITOTINCOME = ITOTINCOME + SACH-INF-BENZUG.   MOVE ITOTINCOME TO ITOTINCOME-1.
MOVE 0 TO NIKMAV NIKWIFMON.
IF TOFES-MEKUZAR = 137
   MOVE 0 TO BMAS IMAS SACHMAS ZIK-ISHA S-WORK-10 BTOTZIK-NEK BNEK-ZIK-053 BTOTZIK
             BSISHAG MHBAS ITOTZIK-NEK INEK-ZIK-053 ITOTZIK.
```

- **`FIL19` לא נטען** — ה־handler שלו (`R03`, שורה 2823) בהערה. ההוספה ל־`SUGTIKH` (סוג התיק, קוד 156) מוסיפה תמיד אפס.
- **ההכנסה הכוללת בפלט כוללת את הרווח האינפלציוני** (`SACH-INF-MESHUT`, `SACH-INF-BENZUG`), שלא היה בה בזמן החישוב.
- **טופס מקוצר (137):** המס **מחושב** במלואו (כל המנועים רצים), ואז מאופס כאן. בפלט יופיעו ההכנסות, אבל לא מס ולא בסיס מקדמות.

## מה יישבר אם תשנו

- **`HISHUV` כאן קובע "זוג או לא".** הערכים 2, 4, 7, 9 = מאוחד. ערך חדש ל־`HISHUV` צריך להיכנס לשני התנאים (12082, 12133).
- **`HISHUV` = 9 לא תמיד אומר מאוחד.** 9 הוא גם "נבחר מאוחד" (מקלט 6) וגם סוג קלט שמחושב כמו 1. תיק שהגיע עם 9 ונשאר נפרד יוצא עם 9 (כי `EZ-RIKUZHON` מעתיקה את `EZ-HISHUV` ל־`HISHUV`, שורה 4559), ו־`HACOL` תחשב לו בסיס מקדמות של זוג. נראה כמו התנגשות של שני שימושים בערך אחד — לא נבדק בריצה ולא ידוע אם סוג 9 מגיע בקלט ([מבט־על §4](10-overview.md#4-מושג-מרכזי-סוג-החישוב)). רשום גם ב־[ממצאים](76-findings.md) (מ5).
- **הבסיס נשען על `MHBAS` מהמנוע שנבחר.** בנפרד שנשאר אחרי השוואה — `MHBAS` הוחזר עם `RESHUMA` ([849](849-hashvaa.md)), כך שזה תקין.
- **השיעורים 45%, 35%, 3%** כתובים בקוד; הם מדיניות שנתית.
- **מענקי הקורונה** הם תוספת של שנים ספציפיות. כשהם יוסרו מהטופס, הקוד יישאר וירוץ על אפסים.
- **שורות 12078–12079 משנות את `BHACHAVODA`** אחרי החישוב. קוד שיוכנס אחריהן ויקרא את השדה יראה הכנסה מעבודה כולל `BHACHMEHKAR`.

## קישורים

[846](846-matan-knasot.md) (`MHBAS` ו־`SIKBAS-SHA`) · [849](849-hashvaa.md) (מה מוחזר אחרי ההשוואה) · [KTIVA](853-ktiva.md) (מה אחר כך) · [830](830-sikumhach-shahar.md) (קיצור הדרך) · [חלק 6 §2](26-foreign-finalisation.md#2-שלב-הסיום--hacol) · [נספח א׳](90-appendix-field-codes.md) (042, 079, 156, 164, 279) · *[מדריך שינוי](73-change-guide.md)*.

<!-- nav:start -->

---

**הקודם:** [HISHUV-ZIKCHUL — זיכוי בגין מס ששולם בחו״ל](851-hishuv-zikchul.md) · [תוכן העניינים](../README.md#תוכן-העניינים) · **הבא:** [KTIVA — כתיבת הפלט וסוף התוכנית (ו־LINK-SHNSHUMA שלא רצה)](853-ktiva.md)

<!-- nav:end -->
