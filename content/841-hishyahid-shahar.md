---
title: HISHYAHID-SHAHAR — כניסה למנוע היחיד וניכויים
level: רמה 4 · פסקה · מנועים
group: רמה 4 — פסקאות
order: 841
---

# `HISHYAHID-SHAHAR` — כניסה למנוע היחיד: ניכויים והכנסה חייבת

> **📍 מיקום בקוד**
> `HISHYAHID-SHAHAR`: שורות **4718–4789** — כניסה, ואחריה שישה מקטעי ניכוי בנפילה: `GIVELEUMIB` (4731), `GIVENIKOIL` (4741), `GIVENIKFILM` (4754), `NIKELSINTMOPB` (4764), `NIKMATARAB` (4773), `NIKYAHID-SHAHARSF` (4777).
> מגיעים אליה ב־`GO TO` מ־[EX-SIKUMHACH](840-ex-sikumhach.md). בסוף נופלים ל־[BEF-B-SHA](842-bef-b-sha.md).

## התפקיד — מה היא עושה ולמה

זה החלק הראשון של מנוע היחיד. הוא עונה על שאלה אחת: **מה ההכנסה החייבת אחרי ניכויים?**

1. קורא ל־`GEMYAHID` — ניכוי הגמל והפנסיה (וגם חישוב `BWORK` / `BNOWORK`, הכנסה מיגיעה ושלא מיגיעה, שמשמשים בהמשך).
2. מוסיף לצובר **`NIKMAV`** את שאר הניכויים, אחד אחרי השני: ביטוח לאומי, נפט, סרטים, מימון מחקר מדעי, וניכוי "מטרה".
3. מחשב את ההכנסה החייבת `BTOTHMNIK = BTOTINCOME − NIKMAV` — אבל **לא פחות** מסכום ההכנסות שממוסות בשיעור קבוע (ראו (ד)).

## איפה זה יושב בתמונה הגדולה

```mermaid
graph TD
  R["EX-SIKUMHACH"] --> H["HISHYAHID-SHAHAR · איפוס צוברי זיכוי"]
  H --> G["GEMYAHID · גמל ופנסיה → NIKMAV · BWORK / BNOWORK"]
  G --> L["GIVELEUMIB · ביטוח לאומי 52%"]
  L --> O["GIVENIKOIL · נפט · עד BTOTINNIK"]
  O --> F["GIVENIKFILM · סרטים · ללא תקרה"]
  F --> M["NIKELSINTMOPB · מימון מחקר · עד 40%"]
  M --> T["NIKMATARAB · מטרה"]
  T --> S["NIKYAHID-SHAHARSF · BTOTHMNIK · רצפה"]
  S --> B["BEF-B-SHA · 842"]
```

## מה נכנס ומה יוצא

- **נכנס:** `BTOTINCOME` ([EZ-RIKUZHON](832-ez-rikuzhon.md)); `BLEUMI` (קוד 030), `EZ-BLEUMI130` (קוד 130), `NIKOIL116` (116), `NIKFILM118` (118), `BMOP05` (005); ההכנסות בשיעור קבוע (`HACHDIRA222`, `HACHDIRA225`, `HACHHIMUR227`, `HACHPENSIA329`, `HACH229`, `ENRGIA335`, `MILUIM-115`, `CHUL443`, `BHACHMUGBAL`, `HACHMEUH123`); הקבוע `AHUZLEUMI` = 52.
- **יוצא:** `NIKMAV` = סך הניכויים; `BTOTNIK` (עותק שלו); `BTOTHMNIK` = הכנסה חייבת, ועותק ב־`SHMOR-TOTHMNIK`; `BTOTINNIK` ו־`BTOTLIFEL` (בסיסים לתקרות, משמשים גם בזיכוי התרומות ב־[844](844-zik-family.md)); הערכים **המוגבלים** נכתבים חזרה לשדות הקלט (`BLEUMI`, `NIKOIL116`, `BMOP05`).

## הקוד, מוסבר

**(א) כניסה.** איפוס של `S-WORK-10` (סכום הזיכויים, ימולא ב־[844](844-zik-family.md)) ו־`BTOTZIK-NEK`, ואז `PERFORM GEMYAHID THRU GEMYAHIDSF` — השגרה המשותפת לארבעת המנועים (שורה 12236; תיעוד מלא: [GEMYAHID](862-gemyahid.md)). היא מוסיפה את ניכוי הגמל ל־`NIKMAV` **ראשונה**, ולכן כל התקרות שאחריה כבר רואות אותו.

**(ב) ביטוח לאומי — `GIVELEUMIB`.**

`📄 SHSHAZ22-Karin.TXT · שורה 4732`

```cobol
COMPUTE BLEUMI ROUNDED = BLEUMI * AHUZLEUMI / 100.        ← 52% מקוד 030
IF BNOWORK < BLEUMI   MOVE BNOWORK TO BLEUMI.             ← עד ההכנסה שלא מיגיעה
COMPUTE BLEUMI = BLEUMI + EZ-BLEUMI130 * AHUZLEUMI / 100. ← ועוד 52% מקוד 130
COMPUTE AVODA-GV = BWORK + BNOWORK.
IF BLEUMI > AVODA-GV   MOVE AVODA-GV TO BLEUMI.           ← עד כל ההכנסה
ADD BLEUMI TO NIKMAV.
```

החלק מקוד 130 **לא** מוגבל ל־`BNOWORK` — רק לסך ההכנסה.

**(ג) נפט, סרטים, מימון מחקר, מטרה.**

`📄 SHSHAZ22-Karin.TXT · שורה 4741`

```cobol
GIVENIKOIL.  COMPUTE BTOTINNIK = BTOTINCOME - HACHDIRA222 - HACHDIRA225 - HACHHIMUR227
                    - HACHPENSIA329 - HACH229 - ENRGIA335 - MILUIM-115 - CHUL443 - BHACHMUGBAL.
             IF NIKOIL116 > BTOTINNIK   MOVE BTOTINNIK TO NIKOIL116.
             ADD NIKOIL116 TO NIKMAV.
GIVENIKFILM. IF NIKFILM118 > 0   ADD NIKFILM118 TO NIKMAV.       ← התקרה הוערה (4756)
             COMPUTE BTOTLIFEL = (BTOTINNIK - NIKMAV) * 0.50.
NIKELSINTMOPB.
             COMPUTE EZRA ROUNDED = (BTOTINNIK - NIKMAV) * 0.40.
             IF BMOP05 > EZRA   MOVE EZRA TO BMOP05.             ← עד 40% מהיתרה
             ADD BMOP05 TO NIKMAV.
NIKMATARAB.  IF BNIKMATARA > 0   ADD BNIKMATARA TO NIKMAV.
```

- `BTOTINNIK` היא ההכנסה **בלי** ההכנסות בשיעור קבוע — התקרות של נפט ומימון המחקר נמדדות מולה.
- **סדר הביצוע משנה את התוצאה:** תקרת מימון המחקר (40%) מחושבת **אחרי** שגמל, ביטוח לאומי, נפט וסרטים כבר ירדו.
- **`BNIKMATARA` אף פעם לא מקבל ערך.** אין בקוד שום `MOVE` או `ADD` אליו, ולכן `NIKMATARAB` לא מוסיפה דבר. (נמצא בקריאת הקוד; לא נבדק בריצה.)

**(ד) הכנסה חייבת — ורצפה.**

`📄 SHSHAZ22-Karin.TXT · שורה 4778`

```cobol
COMPUTE BTOTHMNIK = BTOTINCOME - NIKMAV.
IF BTOTHMNIK < 0   MOVE 0 TO BTOTHMNIK.
COMPUTE EZRA = HACHMEUH123 + HACHDIRA222 + HACHDIRA225 + HACHHIMUR227 + HACHPENSIA329
             + HACH229 + MILUIM-115 + ENRGIA335 + CHUL443 + BHACHMUGBAL.
IF BTOTHMNIK < EZRA   MOVE EZRA TO BTOTHMNIK.                ← רצפה
MOVE NIKMAV TO BTOTNIK.
MOVE BTOTHMNIK TO SHMOR-TOTHMNIK.
```

**הרצפה פירושה:** הניכויים יכולים להוריד רק את ההכנסה הרגילה. ההכנסות בשיעור קבוע שברשימה (שכר דירה 10%, הימורים 35%, משיכת פנסיה וכו׳) נשארות חייבות במלואן, גם אם הניכויים גדולים מכל השאר. הן ימוסו בשיעור הקבוע שלהן ב־[846](846-matan-knasot.md).

## מה יישבר אם תשנו

- **אותו קוד קיים ארבע פעמים.** מקטעי הניכוי מועתקים כמעט מילה במילה במנוע הנפרד (שורות 7023 ו־8328), במאוחד (9684) ובתושב החוץ (11627). שינוי באחד בלבד ייצור הבדל בין המנועים — ובחישוב נפרד/מאוחד גם הבדל בהשוואה.
- **סדר המקטעים.** כל תקרה שנמדדת מול `BTOTINNIK − NIKMAV` תלויה במה שכבר נוסף ל־`NIKMAV`. החלפת סדר משנה סכומים.
- **שלוש רשימות של הכנסות בשיעור קבוע** — ב־`BTOTINNIK`, ברצפה `EZRA`, וב־[BEF-B-SHA](842-bef-b-sha.md) — **אינן זהות** (`HACHMEUH123` נמצא ברצפה אבל לא ב־`BTOTINNIK`; `HACHKABLAN128` רק ב־BEF-B-SHA). הוספת סוג הכנסה חדש בשיעור קבוע דורשת החלטה לגבי כל אחת מהן.
- **הערכים המוגבלים נכתבים על שדות הקלט.** `BLEUMI`, `NIKOIL116`, `BMOP05` מכילים אחרי הפסקה את הסכום **המותר**, לא את מה שדווח. קוד שיקרא אותם אחר כך יראה את הערך המוגבל.
- **`AHUZLEUMI`** (שורה 1607) הוא ערך שנתי.

## קישורים

[EX-SIKUMHACH](840-ex-sikumhach.md) (הניתוב) · [BEF-B-SHA](842-bef-b-sha.md) (השלב הבא) · [EZ-RIKUZHON](832-ez-rikuzhon.md) (`BTOTINCOME`) · [חלק 4 §2](24-individual-engine.md#2-הניכויים--בניית-nikmav) (הסיפור) · [נספח א׳](90-appendix-field-codes.md) (קודים 005, 030, 116, 118, 130) · *[מדריך שינוי](73-change-guide.md)*.

<!-- nav:start -->

---

**הקודם:** [EX-SIKUMHACH — ניתוב למנוע החישוב](840-ex-sikumhach.md) · [תוכן העניינים](../README.md#תוכן-העניינים) · **הבא:** [BEF-B-SHA — שכבות ההכנסה וחישוב המס עליהן](842-bef-b-sha.md)

<!-- nav:end -->
