---
title: KTIVA — כתיבת הפלט וסוף התוכנית (ו־LINK-SHNSHUMA שלא רצה)
level: רמה 4 · פסקה · סיום
group: רמה 4 — פסקאות
order: 853
---

# `KTIVA` + `SHTILAT-ISKOT-HON` — כתיבת הפלט וסוף התוכנית

> **📍 מיקום בקוד**
> `KTIVA`: שורות **12191–12232** — בנפילה מ־[HACOL](852-hacol.md). `SHTILAT-ISKOT-HON`: שורות **13450–13474**, נקראת 14 פעמים.
> **סוף התוכנית:** שורות 12231–12232 — `EXEC CICS RETURN` או `GOBACK`.
> בסוף הדף: `LINK-SHNSHUMA` (17722–17762), **שאינה רצה**.

## התפקיד — מה היא עושה ולמה

כל התוצאות כבר נמצאות ב־`DFHCOMMAREA` — רשומת השומה `RESHUMA` (כולל היומן) התמלאה לאורך הדרך. נשאר רק דבר אחד: **טבלת רווחי ההון בפלט** (`COP-NIS-REVHON`, 14 שורות). `KTIVA` מאפסת אותה ומעתיקה אליה, לכל נספח, את הנתונים מהטבלה הפנימית. אחר כך התוכנית חוזרת למי שקרא לה.

## איפה זה יושב בתמונה הגדולה

```mermaid
graph TD
  H["HACOL · 852"] --> K["KTIVA · איפוס COP-… × 14"]
  K --> C["COP-MIS-REVHON = MISPAR-NISP-RH"]
  C --> S["SHTILAT-ISKOT-HON × 14 · נספח → שורת פלט"]
  S --> Q{"MAKOR = 'CICS'?"}
  Q -->|"כן"| R["EXEC CICS RETURN"]
  Q -->|"לא"| G["GOBACK"]
  L["LINK-SHNSHUMA · 17722"] -.->|"אין קריאה · 4 קריאות בהערה"| X["לא רצה"]
```

## מה נכנס ומה יוצא

- **נכנס:** הטבלה הפנימית של רווחי ההון (`TAVLAT-ISKOT-HON`: `REVAH-…-TAV`, `MAS-SOFI-TAV`, `SIMUN-RH-TAV` …), `MISPAR-NISP-RH`, `MAKOR`.
- **יוצא:** `COP-MIS-REVHON` (מספר הנספחים) ו־`COP-NIS-REVHON (1…14)` — שורת פלט לכל נספח; ושליטה חוזרת למערכת הקוראת.

## הקוד, מוסבר

**(א) איפוס והעתקה.**

`📄 SHSHAZ22-Karin.TXT · שורה 12191`

```cobol
KTIVA.  MOVE 0 TO COP-MIS-REVHON.
        PERFORM VARYING I FROM 1 BY 1 UNTIL I > 14
            MOVE 0 TO COP-REV-KOLEL (I)  COP-REV-REALI (I)  …  (28 שדות)
        END-PERFORM.
        MOVE MISPAR-NISP-RH TO COP-MIS-REVHON.
        PERFORM SHTILAT-ISKOT-HON THRU EX-SHTILAT-ISKOT VARYING I FROM 1 BY 1 UNTIL I > 14.
        IF MAKOR = 'CICS'  EXEC CICS RETURN END-EXEC
        ELSE    GOBACK.
```

**(ב) המיפוי — `SHTILAT-ISKOT-HON`.** שלושה שדות פלט נושאים שם של שיעור **אחר** מזה של הסכום שנכתב אליהם:

`📄 SHSHAZ22-Karin.TXT · שורה 13459`

```cobol
MOVE REVAH-REALI-20-ERC (I)  TO COP-REV-REALI-10 (I).     ← 20% → שדה "10"
MOVE REVAH-REALI-20-ZAR (I)  TO COP-REALI-15-ZR (I).      ← 20% → שדה "15"
MOVE REVAH-REALI-30     (I)  TO COP-REALI-25-ZR (I).      ← 30% → שדה "25"
```

| שדה פנימי | שדה פלט |
|---|---|
| `REVAH-INF-TAV` | `COP-INF-HAYAV` |
| `REVAH-REALI-TAV` | `COP-REV-REALI` |
| `REVAH-KOLEL-TAV` | `COP-REV-KOLEL` |
| `REVAH-REALI-25-TAV` | `COP-REV-REALI-25` |
| `REVAH-REALI-20-ERC` | `COP-REV-REALI-10` ⚠ |
| `REVAH-REALI-15-ERC` | `COP-REV-REALI-15` |
| `REVAH-REALI-35-ERC` | `COP-REV-REALI-35` |
| `REVAH-REALI-20-ZAR` | `COP-REALI-15-ZR` ⚠ |
| `REVAH-REALI-30` | `COP-REALI-25-ZR` ⚠ |
| `REVAH-REALI-SHINUY-TAV` | `COP-REV-REALI-SHINUY` |
| `MAS-SOFI-TAV` | `COP-MAS-SOFI` |
| `SIMUN-RH-TAV` | `COP-SHAYACHUT` (בעלות — **אחרי** המספור מחדש, [837](837-hibur-rechush.md)) |
| `AHUZ-PTOR-SHEV` × 100 | `COP-AHUZ-PTOR-SHEV` |
| `MECHIR-BUY-TAV`, `SHEUR-MAS-GAG-TAV`, `AHUZ-HANACA-SHEV`, `KOD-24`, `FPRISA-TAV`, `KOD-HAFKA-TAV`, `INF-LREALI-TAV`, `HISHUV-HON-TAV`, `KOD-BAAL-MAHUTI-RH` | השדה המקביל (`COP-SCHUM-SALE`, `COP-AHUZ-MAS-GAG` …) |

הסבר סביר: שדות הפלט הוגדרו לשיעורים של שנים קודמות, ובשנים מאוחרות "מוחזרו" לשיעורים חדשים בלי לשנות את השם. **המערכת שקוראת את הפלט צריכה לדעת את המיפוי הזה** — השם לא מספיק. (נמצא בקריאת הקוד; לא נבדק מול המערכת הקוראת.)

**(ג) החזרה.** `MAKOR = 'CICS'` → `EXEC CICS RETURN`; כל ערך אחר → `GOBACK`. שימו לב שבמקומות אחרים (למשל [EX-SIKUMHACH](840-ex-sikumhach.md)) הבדיקה הפוכה — `'BATC'` או `'INTR'` מול "כל השאר". ערך `MAKOR` לא צפוי יקבל `GOBACK` כאן אבל `EXEC CICS RETURN` שם.

**(ד) `LINK-SHNSHUMA` — קוד שלא רץ.**

`📄 SHSHAZ22-Karin.TXT · שורה 6918`

```cobol
***     PERFORM LINK-SHNSHUMA THRU EX-LINK-SHNSHUMA          ← בהערה
```

הפסקה בשורות 17722–17762 בונה אזור תקשורת (`NAT-COM-MHS`) וקוראת לתוכנית NATURAL בשם `SHNSHUMA` — דרך `EXEC CICS LINK PROGRAM ('COBTONAT')` במקוון, או `CALL NAT-BATCH` ב־batch. אבל **ארבע הקריאות אליה** — ביחיד (6918), בנפרד (8221, 9547) ובמאוחד (11487) — **בהערה**, ואין קריאה אחרת. מסביב לכל קריאה יש בלוק בהערה שהעביר את `BMAS` לשדה `MHS-SCHUM-MAS-MAGIA` והחזיר ממנו קיזוז (`MHS-KIZUZ-MHS`).

לכן:

- התוכנית **לא** פונה למערכת השומה. היא מחזירה את התוצאה רק דרך `DFHCOMMAREA`.
- `MHS-KIZUZ-MHS` נשאר תמיד 0, וזו הסיבה שהענף `BMAS-AFTER-MHS` במנוע הנפרד ובמאוחד לא רץ ([847](847-hishnif-shahar.md) (ד)).
- גם הטיפול בשגיאות ב־`LINK-SHNSHUMA` (`TAUT-KIZ`, `EXEC CICS RETURN` מוקדם) לא קורה.

(מתי ולמה הקריאה בוטלה — לא כתוב בקוד. ההערה בשורה 136 מזכירה את `SHNSHUMA` בהקשר של שינוי מ־2010.) רשום גם ב־[ממצאים](76-findings.md) (מ10).

## מה יישבר אם תשנו

- **שדה פלט חדש בטבלת רווחי ההון** = שדה ב־`COP-NIS-REVHON`, שורת איפוס ב־`KTIVA`, ושורת העתקה ב־`SHTILAT-ISKOT-HON`. אורך `DFHCOMMAREA` הוא חוזה עם המערכת הקוראת.
- **שלושת השדות שמם לא מתאים לתוכן** — אל "תתקנו" את המיפוי בלי לתאם עם המערכת הקוראת.
- **החזרת `LINK-SHNSHUMA` לפעולה** אינה הסרת `***` בלבד: צריך גם את הבלוקים שסביב כל קריאה, לוודא ש־`NAT-COM-MHS` עדיין מתאים ל־`SHNSHUMA`, ולבדוק את הענפים של `MHS-KIZUZ-MHS` ששנים לא רצו.
- **אין קוד אחרי `KTIVA`.** כל דבר שצריך לקרות לפני החזרה — צריך להיכנס לפני שורה 12231.

## קישורים

[HACOL](852-hacol.md) (מה קודם) · [MISUI-HON](822-misui-hon.md) (`MAS-SOFI-TAV`) · [837](837-hibur-rechush.md) (המספור של `SIMUN-RH-TAV`) · [847](847-hishnif-shahar.md) (ענף ה־MHS) · [KLIT-I1](811-klit-i1.md) (תחילת התוכנית) · [חלק 6 §7](26-foreign-finalisation.md#7-כתיבת-הפלט--ktiva) · [נספח ב׳](91-appendix-output-codes.md) · *[מדריך שינוי](73-change-guide.md)*.

<!-- nav:start -->

---

**הקודם:** [HACOL — בסיס המקדמות והכנת הפלט](852-hacol.md) · [תוכן העניינים](../README.md#תוכן-העניינים) · **הבא:** [HACH-LHD — שמירת שורה בשומה](861-hach-lhd.md)

<!-- nav:end -->
