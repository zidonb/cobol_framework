---
title: AZMAI-GV — מנהל שלב רווחי ההון
level: רמה 4 · פסקה · רווחי הון
group: רמה 4 — פסקאות
order: 820
---

# `AZMAI-GV` — מנהל שלב רווחי ההון

> **📍 מיקום בקוד**
> שורות **4155–4190** (כולל `EX-AZMAI-GV`) · אין `PERFORM` אליה — נכנסים בנפילה מ־[SOF-TEINA](815-sof-teina.md), בסוף שלב הטעינה. היציאה היא `GO TO SIKUMHACH-SHAHAR` — תחילת שלב ההכנות.
> קוראת ל־`HIPUS-HACH-LOKAVIL`, [KLITAT-REVAHON](821-klitat-revahon.md), [REVAH-AFT-KIZUZH](824-revah-aft-kizuzh.md) ו־[BAHUZ/IAHUZ/MAHUZ-MEMUZA](825-ahuz-memuza.md).

## התפקיד — מה היא עושה ולמה

`AZMAI-GV` היא **מנהלת העבודה** של שלב רווחי ההון: היא כמעט לא מחשבת בעצמה, אלא מריצה את שגרות השלב בסדר הנכון — קודם מסדרת כל נספח בנפרד (בעלות, קיזוז הפסדים, פריסה), אחר כך מחשבת לכל נספח את הרווח שאחרי הקיזוז ואת המסים המיוחדים, ולבסוף מחשבת אחוזי פטור ממוצעים. בתחילתה היא מטפלת גם במקרה של **טופס מקוצר**.

הנתונים שעליהם היא עובדת מגיעים כמעט כולם **מבחוץ**: רשומת הנספחים `KOVEZ-NIS-REVHON-113` וטבלת העבודה `TAVLAT-ISKOT-HON` (14 נספחים לכל היותר) הן חלק מ־`DFHCOMMAREA`, ושדות כמו `REVAH-REALI-TAV`, `SHEUR-MAS-GAG-TAV` או `AHUZ-PTOR-SHEV` לא נכתבים בשום מקום בתוכנית לפני השלב הזה — המערכת הקוראת שולחת אותם מוכנים. מספר הנספחים, `BNISPACHIM`, נטען מקוד טופס 054 (`R54`).

## איפה זה יושב בתמונה הגדולה

```mermaid
graph TD
  ST["SOF-TEINA · סוף הטעינה"] --> AZ["AZMAI-GV"]
  AZ --> M{"TOFES-MEKUZAR = 137?"}
  M -->|"כן"| Z["איפוס סכומי קצבה · 135 / 180 · FALMAN"]
  M -->|"לא"| H["HIPUS-HACH-LOKAVIL · J = 1..45"]
  Z --> H
  H --> K["KLITAT-REVAHON · לכל נספח"]
  K --> R["REVAH-AFT-KIZUZH · לכל נספח"]
  R --> AV["BAHUZ / IAHUZ / MAHUZ-MEMUZA · רק אם יש פטור שבח"]
  AV --> EX["EX-AZMAI-GV · GO TO SIKUMHACH-SHAHAR"]
  EX --> PREP["שלב ההכנות · חלק 3"]
```

## מה נכנס ומה יוצא

- **נכנס:** `BNISPACHIM`; רשומת הנספחים `KOVEZ-NIS-REVHON-113` (סוג עסקה, בעלות, בקשת פריסה ועד 20 שורות פעולה לכל נספח); טבלת `TAVLAT-ISKOT-HON` (סכומי הרווח לפי סוג, שיעור מס התקרה, אחוז פטור משבח); `TOFES-MEKUZAR`.
- **יוצא:** טבלת `TAVLAT-ISKOT-HON` מעודכנת — רווחים אחרי קיזוז, `MAS-GAG-TAV`, `MAS-INF-TAV`, מס הפריסה `SACH-MAS-MPRISA-TAV`; סכומי דירת מגורים; אחוזי הפטור הממוצעים `BAHUZ/IAHUZ/MAHUZ-MEMUZA-PTORSHEV`; והחזרת `HANMAK`/`GERAON` לשדות הקלט.

## הקוד, מוסבר

**(א) טופס מקוצר.** אם הדוח הוגש במסלול המקוצר (`TOFES-MEKUZAR = 137`, נקבע ב־`R255`), מתאפסים הסכומים שנטענו מקודי הקצבה 135 ו־180 ו־`FALMAN`:

`📄 SHSHAZ22-Karin.TXT · שורה 4156`

```cobol
IF TOFES-MEKUZAR = 137
   MOVE 0 TO BZIKA BKIZVA-152 EZ-NIKBAAL135          ← מה ש־R135 צבר
   MOVE 0 TO IZIKA IKIZVA-152 EZ-NIKISHA180          ← מה ש־R180 צבר
   MOVE 0 TO FALMAN                                  ← מה ש־R26 שמר
END-IF.
```

שימו לב לסדר: [SOF-TEINA](815-sof-teina.md) כבר רשמה את `BZIKA`/`IZIKA` ביומן הפלט (כקודים 35/80) **לפני** האיפוס הזה, ו־`R135`/`R180` רשמו את 135/180. אצל מגיש טופס מקוצר הסכומים מופיעים אפוא ביומן, אך אינם משתתפים בחישוב.

**(ב) סריקה שכבר לא משפיעה — `HIPUS-HACH-LOKAVIL`.** לולאה על 45 המקומות הראשונים ברשימת הקלט, שמדליקה את `SW-LOKAVILB` / `SW-LOKAVILI` אם מופיעים קודים 151/152/162 או 171/175/178:

`📄 SHSHAZ22-Karin.TXT · שורה 4161`

```cobol
PERFORM HIPUS-HACH-LOKAVIL VARYING J FROM 1 BY 1 UNTIL J > 45.
…
HIPUS-HACH-LOKAVIL.
    IF IN-NIG-COD (J) = 151 OR 152 OR 162   MOVE 1 TO SW-LOKAVILB.
    IF IN-NIG-COD (J) = 171 OR 175 OR 178   MOVE 1 TO SW-LOKAVILI.
```

השימוש היחיד במתגים האלה היה בתחילת `KLITAT-REVAHON` (שורות 4292–4297), והוא **מוער**. כיום אף פסקה לא קוראת אותם — הסריקה רצה ואין לה השפעה. (וגם כשפעלה, היא בדקה רק 45 מתוך 64 המקומות.)

**(ג) שלוש לולאות על הנספחים.** הלב של הפסקה — שלוש לולאות `PERFORM … VARYING`, כל אחת על כל הנספחים:

`📄 SHSHAZ22-Karin.TXT · שורה 4164`

```cobol
PERFORM KLITAT-REVAHON THRU EX-KLITAT-REVAHON
        VARYING I-NIS FROM 1 BY 1 UNTIL I-NIS > BNISPACHIM.   ← בעלות, קיזוז, פריסה
MOVE 0 TO BSW-YESH-PTOR-SHEV ISW-YESH-PTOR-SHEV MSW-YESH-PTOR-SHEV.
PERFORM REVAH-AFT-KIZUZH THRU EX-REVAH-AFT-KIZUZH
        VARYING I FROM 1 BY 1 UNTIL I > BNISPACHIM.          ← רווח כולל, מס תקרה, 10% אינפלציוני
IF BSW-YESH-PTOR-SHEV = 1
   PERFORM BAHUZ-MEMUZA THRU EX-BAHUZ-MEMUZA
           VARYING I FROM 1 BY 1 UNTIL I > BNISPACHIM         ← ממוצע פטור — רשום
END-IF.
… IAHUZ-MEMUZA (בן/בת זוג) · MAHUZ-MEMUZA (שניהם יחד)
```

הסדר מחייב: הלולאה השנייה צריכה את הרווחים **אחרי** הקיזוז שבראשונה, והשלישית צריכה את הסכומים והמתגים שהשנייה צברה.

**(ד) סיום.** ערכי `HANMAK` ו־`GERAON` (שנקבעו ב־[KLIT-I1](811-klit-i1.md)) מועתקים חזרה לשדות הקלט, שני צוברים מתאפסים, ותווית היציאה — בניגוד לרוב תוויות `EX-` — אינה `EXIT` אלא קפיצה:

`📄 SHSHAZ22-Karin.TXT · שורה 4185`

```cobol
MOVE HANMAK TO IN-HANMAKA.
MOVE GERAON TO IN-GERAON.
MOVE 0 TO SADE8084.   MOVE 0 TO SADOT-80180.
EX-AZMAI-GV.
GO TO SIKUMHACH-SHAHAR.
```

## מה יישבר אם תשנו

- **אין בדיקה ש־`BNISPACHIM` ≤ 14.** הטבלאות מוגדרות `OCCURS 14`; ערך גדול יותר מקוד 054 יגרום ללולאות לקרוא ולכתוב מעבר לסוף הטבלה. הגבול נשען על המערכת הקוראת.
- **סדר שלוש הלולאות** מחייב (ראו ג). אל תעבירו את הממוצעים לפני `REVAH-AFT-KIZUZH`.
- **שלושת המתגים `?SW-YESH-PTOR-SHEV`** מאופסים כאן, לפני הלולאה השנייה; הסכומים `?SAC-REV-REALI-PTORSHEV` שהיא צוברת **אינם** מאופסים כאן — הם נשענים על האיפוס הכללי של [KLIT-I1](811-klit-i1.md).
- **`EX-AZMAI-GV` אינה `EXIT`.** מי שיוסיף `PERFORM AZMAI-GV THRU EX-AZMAI-GV` יקבל קפיצה ל־`SIKUMHACH-SHAHAR` מתוך ה־`PERFORM`, ולא חזרה.
- **`HIPUS-HACH-LOKAVIL`** — אפשר להשאיר; אם מחזירים לשימוש את המתגים, זכרו את הגבול 45.

## קישורים

[חלק 2 §2](22-capital-gains.md#2-azmai-gv--מנהל-התהליך) (הסיפור) · [KLITAT-REVAHON](821-klitat-revahon.md) · [קיזוז הפסדים](823-kizuz-hefsedim.md) · [פריסה](826-prisat-hon.md) · [REVAH-AFT-KIZUZH](824-revah-aft-kizuzh.md) · [ממוצע הפטור](825-ahuz-memuza.md) · [MISUI-HON](822-misui-hon.md) (המיסוי עצמו, במנועים) · [חלק 3](23-preparation.md) (השלב הבא).

<!-- nav:start -->

---

**הקודם:** [SOF-TEINA — סיום הטעינה ורישום נתוני המקור](815-sof-teina.md) · [תוכן העניינים](../README.md#תוכן-העניינים) · **הבא:** [KLITAT-REVAHON — קליטת נספח רווח הון](821-klitat-revahon.md)

<!-- nav:end -->
