---
title: BEF-B-SHA — שכבות ההכנסה וחישוב המס עליהן
level: רמה 4 · פסקה · מנועים
group: רמה 4 — פסקאות
order: 842
---

# `BEF-B-SHA` + `BEFMAS-SHA-BSF` — שכבות ההכנסה וחישוב המס עליהן

> **📍 מיקום בקוד**
> `BEF-B-SHA`: שורות **4790–4972**; `BEFMAS-SHA-BSF`: שורות **4973–5004**. בנפילה מ־[HISHYAHID-SHAHAR](841-hishyahid-shahar.md); בסוף נופלים לשגרות הזיכוי ([844](844-zik-family.md)).
> נקראות מכאן: `BHORADAT-NIK` (16225), `IPUS-TABMAS` (13735), [MASROUT](843-masrout.md) (13640), [MISUI-HON](822-misui-hon.md) (13756).

## התפקיד — מה היא עושה ולמה

שני הצעדים האלה הופכים את ההכנסה החייבת למס — לפני זיכויים והנחות.

1. **`BEF-B-SHA` מסדרת את ההכנסה בשכבות.** קודם מוציאה מההכנסה את מה שממוסה בשיעור קבוע. את השאר היא מסדרת כ"ערימה": למטה ההכנסה הרגילה, מעליה רווח ההון של כל נספח, מעליהם הכנסות שיש להן שיעור מס מרבי (פטנט, דמי מפתח, חקלאות). לכל קומה בערימה נשמר **הסכום המצטבר עד אליה**.
2. **`BEFMAS-SHA-BSF` מחשבת את המס.** [MASROUT](843-masrout.md) מחשבת מס לכל קומה, ו־[MISUI-HON](822-misui-hon.md) מוסיפה לקומות של רווחי ההון את המס בשיעורים הקבועים.

למה ערימה? כי המס על הכנסה נוספת תלוי במה שכבר מתחתיה. רווח הון שיושב מעל הכנסה גבוהה נופל במדרגה גבוהה. ההפרש בין המס על קומה לבין המס על הקומה שמתחתיה הוא **המס על מה שנוסף בקומה הזו**.

## איפה זה יושב בתמונה הגדולה

```mermaid
graph TD
  A["841 · BTOTHMNIK"] --> B["BEF-B-SHA · הוצאת הכנסות בשיעור קבוע"]
  B --> HN["BHORADAT-NIK · ריבית ודיבידנד → EZRA-…"]
  HN --> L["21 קומות מצטברות · MSMUGBAL … MSRAGIL"]
  L --> R["BTOTHMNIK משוחזר"]
  R --> C["BEFMAS-SHA-BSF · IPUS-TABMAS 1–21"]
  C --> M["MASROUT · מס לכל קומה → MASTABB1"]
  M --> H["MISUI-HON × 14 · מס קבוע לרווחי ההון → MASTABB1(15…2)"]
  H --> Z["844 · זיכויים"]
```

## מה נכנס ומה יוצא

- **נכנס:** `BTOTHMNIK` ([841](841-hishyahid-shahar.md)); ההכנסות בשיעור קבוע; הכנסות בשיעור מרבי — `BHACHAKLAY-149` (חקלאות), `BMAFT` (דמי מפתח), `BHACHMEHKAR`, `BPATENT`, `BPTORMK`; לכל נספח רווח הון — `KOD-24`, `FPRISA-TAV`, `REVAH-REALI-TAV`, `HELEK-REALI-LPRISA-TAV`.
- **יוצא:** 21 הקומות (`MSMUGBAL`…`MSRAGIL`); `EZRA-…` — כמה מכל הכנסה בשיעור קבוע נשאר חייב אחרי הניכויים ([846](846-matan-knasot.md) ממסה אותם); `MASTABB1(1…21)` — המס לכל קומה; `MAS-SOFI-TAV(I)` — המס הסופי לכל נספח.

## הקוד, מוסבר

**(א) הוצאת ההכנסות בשיעור קבוע.**

`📄 SHSHAZ22-Karin.TXT · שורה 4791`

```cobol
SUBTRACT HACHMEUH123   FROM BTOTHMNIK.      SUBTRACT HACHKABLAN128 FROM BTOTHMNIK.
SUBTRACT HACHDIRA222   FROM BTOTHMNIK.      SUBTRACT HACHDIRA225   FROM BTOTHMNIK.
SUBTRACT HACHHIMUR227  FROM BTOTHMNIK.      SUBTRACT ENRGIA335     FROM BTOTHMNIK.
SUBTRACT HACHPENSIA329 FROM BTOTHMNIK.      SUBTRACT MILUIM-115    FROM BTOTHMNIK.
SUBTRACT HACH229       FROM BTOTHMNIK.      SUBTRACT CHUL443       FROM BTOTHMNIK.
SUBTRACT BHACHMUGBAL   FROM BTOTHMNIK.
MOVE 1 TO SW-NIFRAD.                                  ← "מחשבים את הרשום"
PERFORM BHORADAT-NIK THRU EX-BHORADAT-NIK.
MOVE BTOTHMNIK TO MSMUGBAL.
```

**(ב) `BHORADAT-NIK` — מי סופג את הניכויים** (פירוט: [866](866-bhoradat-nik.md)). השגרה (16225–16427) מוציאה מ־`BTOTHMNIK` את הריבית, הדיבידנד ורווחי ההון בשיעור קבוע, **מהשיעור הנמוך לגבוה**: 10% → 12% → 15% → 20% → 25% → 30% → 35%. כל אחד יוצא רק עד מה שנשאר. התוצאה נשמרת ב־`EZRA-…` (למשל `EZRA-RIB15-078`, `EZRA-BDIVIDEND`). המשמעות: אם הניכויים גדולים, מה **שלא** נשאר חייב הוא ההכנסה בשיעור הגבוה — הסדר מיטיב עם הנישום. מה שנשאר ב־`BTOTHMNIK` הוא ההכנסה שממוסה בשכבות.

**(ג) בניית הקומות.** כל קומה = הקודמת פחות סוג הכנסה אחד:

`📄 SHSHAZ22-Karin.TXT · שורה 4809`

```cobol
COMPUTE MSMUG30    = MSMUGBAL.
COMPUTE MSMAFT     = MSMUG30 - BHACHAKLAY-149.
COMPUTE MSPATENT   = MSMAFT - BMAFT - BHACHMEHKAR.
COMPUTE MSDIVPATUR = MSPATENT - BPATENT.
COMPUTE MSPRYON    = MSDIVPATUR.
COMPUTE MSHONPT    = MSPRYON - BPTORMK.
IF KOD-24 (1) = 1   COMPUTE MSREV1 = MSHONPT
ELSE IF FPRISA-TAV (1) > 0  COMPUTE MSREV1 = MSHONPT - HELEK-REALI-LPRISA-TAV (1)
     ELSE                   COMPUTE MSREV1 = MSHONPT - REVAH-REALI-TAV (1).
…  אותו דבר עד MSREV14 = MSRAGIL  (14 נספחים)
MOVE SHMOR-TOTHMNIK TO BTOTHMNIK.                     ← שחזור
```

הקומות הן שורות בטבלה `TAVLATEZER` (שורה 1791). לכל שורה יש גם **שיעור מרבי** (`SMIG`) ו**סף** (`HMIG`) — מעל הסף, ההכנסה בקומה ממוסה בשיעור המרבי ולא לפי המדרגות ([843](843-masrout.md)):

| שורה | קומה | מה נוסף בה | שיעור מרבי · סף |
|---|---|---|---|
| 1 | `MSRAGIL` (= `MSREV14`) | ההכנסה הרגילה | 47% · 514,920 |
| 2–15 | `MSREV13` … `MSREV1`, `MSHONPT` | הרווח הריאלי של נספח 14 (שורה 2) … נספח 1 (שורה 15) | 47% · 514,920 (שורות 4–5: **502,920**) |
| 16 | `MSPRYON` | `BPTORMK` | 47% · 514,920 |
| 17 | `MSDIVPATUR` | — (שווה לשורה 16) | 45% · 514,920 |
| 18 | `MSPATENT` | `BPATENT` | 40% · 514,920 |
| 19 | `MSMAFT` | `BMAFT` + `BHACHMEHKAR` | 35% · 514,920 |
| 20 | `MSMUG30` | `BHACHAKLAY-149` | 30% · 178,080 |
| 21 | `MSMUGBAL` | — (שווה לשורה 20) | 25% · 0 |

- **אין כאן בדיקת בעלות.** כל 14 הנספחים נכנסים לערימה, בלי לבדוק את `SIMUN-RH-TAV`. מנוע היחיד מניח שאחרי `HACHANOT-YAHID` כל הנספחים של הרשום (0). במנוע הנפרד, לעומת זאת, כל מעבר לוקח רק את הנספחים שלו ו"דוחס" אותם ([847](847-hishnif-shahar.md) (ב)). אם בכל זאת יגיע לכאן נספח של בן/בת הזוג (3), הרווח שלו ייכנס להכנסת הרשום, ו־`MISUI-HON` (שמדלגת עליו בלי להוריד את `J`) תשייך את המס של הנספחים שאחריו לשורה הלא נכונה.
- **`KOD-24 (I) = 1`** — הרווח של הנספח לא נכנס לערימה (הקומה שלו ריקה), כי הוא ממוסה בשיעור קבוע של 20% ("מוגן", [866](866-bhoradat-nik.md)). בנספח עם פריסה נכנס לערימה רק החלק שלא נפרס (`HELEK-REALI-LPRISA-TAV`).
- **שורות 4–5** (נספחים 12 ו־11; ההערות בקוד מעל השורות האלה אומרות "MEISKA - 11" ו־"MEISKA - 10", כי הן ממוספרות לפי שם השדה `MSREVn`, והשכבה בשורה של `MSREVn` היא הרווח של נספח n+1) הן היחידות עם סף 502,920 במקום 514,920. ב־[843](843-masrout.md) רואים שהמשמעות היא שרווח בנספחים האלה, בטווח שבין 247,440 ל־514,920, ימוסה ב־47% ולא ב־35%. **נראה כמו ערך שלא עודכן** — לא נבדק מול דרישה או ריצה. · רשום גם ב־[ממצאים](76-findings.md) (מ3, מ17).

**(ד) חישוב המס — `BEFMAS-SHA-BSF`.**

`📄 SHSHAZ22-Karin.TXT · שורה 4974`

```cobol
PERFORM IPUS-TABMAS VARYING I28 FROM 1 BY 1 UNTIL I28 > 21.     ← איפוס המס בכל השורות
PERFORM MASROUT THRU MASROUTSF.                                  ← מס לכל קומה
MOVE 1 TO SW-NIFRAD.   MOVE 15 TO J.
MOVE 0 TO HACH-REALI TIKHONCHUL …   INITIALIZE TAVMAS-CHUL.
PERFORM MISUI-HON THRU EX-MISUI-HON VARYING I FROM 1 BY 1 UNTIL I > 14.
```

`MISUI-HON` עוברת על 14 הנספחים, ו־`J` יורד מ־15 ל־2. לכן נספח 1 מוסיף את המס הקבוע שלו לשורה 15 — **אותה שורה** שבה `MASROUT` שמה את המס השולי על הרווח הריאלי שלו. בסוף, `MASTABB1(J)` מחזיק את **כל** המס של הנספח, והוא נשמר ב־`MAS-SOFI-TAV(I)`. הנספחים שאינם של הרשום מדולגים לפי `SIMUN-RH-TAV` (ראו [822](822-misui-hon.md)).

## מה יישבר אם תשנו

- **14 בלוקים כמעט זהים** (שורות 4821–4960). נספח חמישה־עשר דורש בלוק, שורה ב־`TAVLATEZER`, הרחבת `OCCURS` בטבלאות, ושינוי בלולאות `I > 14` ו־`I28 > 21` — ויש עוד שלושה מנועים עם אותו קוד.
- **סדר הקומות הוא סדר המיסוי.** מה שלמטה נהנה מהמדרגות הנמוכות. העברת סוג הכנסה לקומה אחרת משנה את המס.
- **שורות 4–5 עם 502,920** — אם זו טעות, התיקון הוא בשורות 1825 ו־1834 בלבד. אם זה מכוון, כדאי לתעד למה.
- **`BTOTHMNIK` משוחזר** בסוף `BEF-B-SHA` (מ־`SHMOR-TOTHMNIK`). קוד שיוכנס לפני השחזור יראה את הערך אחרי ההפחתות.
- **`MASTABB1(15…2)` משמש גם את `MASROUT` וגם את `MISUI-HON`.** שינוי בכיוון של `J` או בערך ההתחלתי שלו (15) ישייך מס לנספח הלא נכון.
- **`BHORADAT-NIK` רגישה לסדר** — ראו גם [מדריך שינוי](73-change-guide.md).

## קישורים

[HISHYAHID-SHAHAR](841-hishyahid-shahar.md) (ההכנסה החייבת) · [MASROUT](843-masrout.md) (איך מחושב המס לכל קומה) · [MISUI-HON](822-misui-hon.md) (המס הקבוע על רווחי ההון) · [ZIK…](844-zik-family.md) (השלב הבא) · [פריסה](826-prisat-hon.md) (`HELEK-REALI-LPRISA-TAV`) · [חלק 4 §3](24-individual-engine.md#3-הפרדת-ההכנסות-לפי-אופן-המיסוי) · *[מילון מבני נתונים](74-data-structures.md)*.

<!-- nav:start -->

---

**הקודם:** [HISHYAHID-SHAHAR — כניסה למנוע היחיד וניכויים](841-hishyahid-shahar.md) · [תוכן העניינים](../README.md#תוכן-העניינים) · **הבא:** [MASROUT — מס לפי מדרגות לכל קומת הכנסה](843-masrout.md)

<!-- nav:end -->
