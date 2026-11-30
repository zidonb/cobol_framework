---
title: BHORADAT-NIK / IHORADAT-NIK — מי סופג את הניכויים
level: רמה 4 · משפחה · שגרות עזר
group: רמה 4 — פסקאות
order: 866
---

# `BHORADAT-NIK` / `IHORADAT-NIK` + `HORADA-REVHON-…` — מי סופג את הניכויים

> **📍 מיקום בקוד**
> `BHORADAT-NIK`: שורות **16225–16428**. `IHORADAT-NIK`: שורות **16430–16627** (בן/בת הזוג). חמש שגרות לרווחי הון: `HORADA-REVHON-15` (16648), `HORADA-REVHON-20` (16678), `HORADA-REVHON-25` (16737), `HORADA-REVHON-30` (16787), `HORADA-REVHON-35` (16822). (`HORADA-REVHON-10` בשורה 16628 — בהערה.)
> `BHORADAT-NIK` נקראת ב־`BEF-B-SHA` של כל מנוע (4803, 8399, 9979, 11698); `IHORADAT-NIK` — במעבר בן/בת הזוג בנפרד (7088).

## התפקיד — מה היא עושה ולמה

אחרי הניכויים, `BTOTHMNIK` הוא סך ההכנסה החייבת — כולל ריבית, דיבידנד ורווחי הון שממוסים בשיעור קבוע. השגרה **מפרקת** אותו:

- היא מוציאה ממנו כל הכנסה בשיעור קבוע, **מהשיעור הנמוך לגבוה**, ושומרת כמה מכל אחת נשאר חייב — בשדות `EZRA-…` (ריבית ודיבידנד) ו־`REALI-…-HMNIK (K)` (רווחי הון, לכל נספח).
- מה שנשאר ב־`BTOTHMNIK` הוא ההכנסה הרגילה, שממנה [842](842-bef-b-sha.md) בונה את השכבות.

אם הניכויים גדולים, `BTOTHMNIK` "נגמר" באמצע הרשימה: ההכנסות בשיעור הגבוה מקבלות פחות, או אפס. כלומר, **הניכויים מקזזים קודם את ההכנסה שממוסה הכי גבוה** — הסדר שמיטיב עם הנישום.

## איפה זה יושב בתמונה הגדולה

```mermaid
graph TD
  B["BEF-B-SHA · BTOTHMNIK אחרי ניכויים"] --> H["BHORADAT-NIK"]
  H --> A10["10%: ריבית 076, 074"]
  A10 --> A12["12%: דיבידנד 231"]
  A12 --> A15["15%: HORADA-REVHON-15 · ריבית 078 · דיבידנד"]
  A15 --> A20["20%: HORADA-REVHON-20 · ריבית 126, 067 · 173"]
  A20 --> A25["25%: HORADA-REVHON-25 · 142, 157, 174, 320, 355, 141"]
  A25 --> A30["30%: HORADA-REVHON-30 · 055, 356"]
  A30 --> A35["35%: HORADA-REVHON-35 · 050"]
  A35 --> R["מה שנשאר = הכנסה רגילה → MSMUGBAL"]
  A10 -.-> E["EZRA-… → 846 · REALI-…-HMNIK → MISUI-HON"]
```

## מה נכנס ומה יוצא

- **נכנס:** `BTOTHMNIK`; ההכנסות בשיעור קבוע (`BHACHRIB10-076` …, `BDIVIDEND`, `DIVMUADAF-173` …); לכל נספח רווח הון: `REVAH-REALI-…`, `HELEK-…-LPRISA-TAV`, `KOD-24`, `SW-MAHUTI`, `HISHUV-HON-TAV`, `SIMUN-RH-TAV`; `SW-NIFRAD`, `SW-HACHKATAN-ISHA`.
- **יוצא:** `BTOTHMNIK` מוקטן; כ־20 שדות `EZRA-…` (מאופסים בתחילה, שורות 16231–16238); `TAVLAT-HON-HMNIK` — לכל נספח `REALI-15-HMNIK`, `REALI-20-MUGAN-HMNIK`, `REALI-25-HMNIK`, `REALI-20-HMNIK`, `REALI-20-ZAR-HMNIK`, `REALI-SHINUY-HMNIK`, `REALI-30-HMNIK`, `REALI-35-HMNIK`; `EZRA-BHACHMUGBAL`.

## הקוד, מוסבר

**(א) הדפוס — אותו בלוק כ־25 פעמים.**

`📄 SHSHAZ22-Karin.TXT · שורה 16273`

```cobol
IF BHACHRIB15-078 > 0
   IF BHACHRIB15-078 > BTOTHMNIK
      MOVE BTOTHMNIK TO EZRA-RIB15-078          ← נשאר פחות מההכנסה — מקבל את מה שנשאר
      MOVE 0 TO BTOTHMNIK
   ELSE
      MOVE BHACHRIB15-078 TO EZRA-RIB15-078     ← כל ההכנסה חייבת
      SUBTRACT BHACHRIB15-078 FROM BTOTHMNIK.
```

**(ב) הסדר המלא.**

| שיעור | רווחי הון (לכל נספח) | ריבית ודיבידנד |
|---|---|---|
| 10% | — | `BHACHRIB10-076`, `BHACHRIB10-074` |
| 12% | — | `BHACHDIV12-231` |
| 15% | `REVAH-REALI-15-ERC` | `BHACHRIB15-078`, `BDIVIDEND` |
| 20% | `KOD-24 = 1`: `REVAH-REALI-TAV` ("מוגן"); 25 של לא־מהותי (או דירה, 50); `-20-ERC`; `-20-ZAR` | `BHACHRIB20-126`, `BHACHRIB20-067`, `DIVMUADAF-173` |
| 25% | 25 של מהותי (לא 50); שינוי של לא־מהותי | `BHACHRIB25-142`, `BHACHRIB25-157`, `DIVZARA-174`, `DIVMAHUTI-320`, `HALUKA355`, `BHACHDIV25-141` |
| 30% | שינוי של מהותי; `REVAH-REALI-30` | `BHACHDIV30-055`, `HALUKA356` |
| 35% | `REVAH-REALI-35-ERC` | `BHACH35-050` |

- **`KOD-24 (K) = 1`** — כאן מתברר מה הוא: הרווח הריאלי של הנספח ממוסה בשיעור קבוע של 20% ("מוגן", `REALI-20-MUGAN-HMNIK`), ולכן גם לא נכנס לשכבות ([842](842-bef-b-sha.md)).
- **`DIVZARA-174`** ממוסה ב־`HEVMAS` (23%), אבל יושב בקבוצת ה־25%.
- **רווחי ההון עוברים דרך `EZ-TOTHMNIK`**: השגרה מעתיקה את `BTOTHMNIK` ל־`EZ-TOTHMNIK`, קוראת ל־`HORADA-REVHON-…`, ומעתיקה בחזרה.

**(ג) סינון בעלות בנספחים.** כל `HORADA-REVHON-…` מדלגת על נספח:

```cobol
IF (SW-NIFRAD = 1 AND SIMUN-RH-TAV (K) NOT = 0) OR
   (SW-NIFRAD = 2 AND SIMUN-RH-TAV (K) NOT = 3) OR
   (SW-NIFRAD = 0 AND SIMUN-RH-TAV (K) = 3 AND SW-HACHKATAN-ISHA > 0)
    MOVE 0 TO DUMMY                              ← לא של מי שמחושב
```

זה אותו סינון כמו ב־`MISUI-HON` — אבל **כאן הוא קיים גם במנוע היחיד** (`SW-NIFRAD = 1`), שלא מסנן בשכבות ([842](842-bef-b-sha.md)).

**(ד) מי משתמש בתוצאה.** `MISUI-HON` ממסה את `REALI-…-HMNIK` (לא את הרווח המקורי) — כלומר רק את מה שנשאר חייב אחרי הניכויים ([822](822-misui-hon.md)). `MATAN-KNASOT` ממסה את `EZRA-…` ([846](846-matan-knasot.md) (ג)). `HAN-GIL60` משתמשת בשניהם ([845](845-hishuv-hanacha.md)).

**(ה) בן/בת הזוג — `IHORADAT-NIK`.** אותה רשימה עם שדות `I…` (`IHACHRIB10-316` …) ו־`ITOTHMNIK`.

## מה יישבר אם תשנו

- **הסדר הוא החלטת מדיניות.** הפיכתו (מהגבוה לנמוך) תגרום לניכויים לקזז הכנסה זולה — ותעלה מס.
- **הכנסה חדשה בשיעור קבוע** = בלוק כאן (במקום הנכון לפי השיעור), שדה `EZRA-…` חדש (ואיפוס בשורות 16231–16238), שורה ב־`MATAN-KNASOT`, ב־`IHORADAT-NIK`, וברשימות של [841](841-hishyahid-shahar.md) / [842](842-bef-b-sha.md).
- **שיעור שמשתנה** (למשל 25% → 28%) מחייב **להזיז** את הבלוק לקבוצה הנכונה, לא רק לשנות את השיעור ב־846.
- **`EZ-TOTHMNIK` הוא שדה עבודה משותף** לחמש השגרות. קוד שיוכנס בין ההעתקה לקריאה ישבור את הסכום.

## קישורים

[BEF-B-SHA](842-bef-b-sha.md) (מי קורא, ומה נעשה עם השארית) · [MISUI-HON](822-misui-hon.md) (`REALI-…-HMNIK`) · [846](846-matan-knasot.md) (`EZRA-…`) · [845](845-hishuv-hanacha.md) · [847](847-hishnif-shahar.md) (`IHORADAT-NIK`) · *[מדריך שינוי](73-change-guide.md)*.

<!-- nav:start -->

---

**הקודם:** [HISHUV-NEK-YELED-…-2012 — נקודות זיכוי לילדים לפי גיל](865-nek-yeled-2012.md) · [תוכן העניינים](../README.md#תוכן-העניינים) · **הבא:** [HACH-LHD-RECHUSH / HACH-LHD-CHUL — רישום רכוש וחו״ל ביומן](867-hach-lhd-rechush.md)

<!-- nav:end -->
