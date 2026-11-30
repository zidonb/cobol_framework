---
title: PRISAT-HON — פריסת רווח הון ומס לפי שנים קודמות
level: רמה 4 · פסקה · רווחי הון
group: רמה 4 — פסקאות
order: 826
---

# פריסת רווח הון — `KLITAT-PRISA` → `PRISAT-HON` → `HISHUV-MAS-PRISA`

> **📍 מיקום בקוד**
> שורות **4311–4492** · תשע תוויות שעובדות כמנגנון אחד:
> `KLITAT-PRISA` (4311) — נכנסים אליה **בנפילה** מתוך [KLITAT-REVAHON](821-klitat-revahon.md), באותו `PERFORM … THRU EX-KLITAT-REVAHON`;
> `BDIKAT-PRISA` (4406) — קריאת שורות הפריסה; `PRISAT-HON` (4421) → `PRIS-1` (4423) → `PRIS-2` (4429) — חלוקת הרווח;
> `HISHUV-MAS-PRISA` (4434) → `HMP1` (4446) → `HMP2` (4454) → `SOF-HISHUV-BENAIM` (4466) — המס לכל שנה.
> ובנוסף `IPUS-PRISA` (4321), שמאפסת את מערכי הפריסה בתחילת כל נספח.

## התפקיד — מה היא עושה ולמה

רווח הון נבנה לאורך שנים, אבל נרשם כולו בשנת המכירה — ועלול "להקפיץ" את הנישום למדרגת מס גבוהה. **פריסה** מאפשרת לחלק את הרווח הריאלי בין שנת המכירה לבין שנים קודמות, ולמסות כל חלק **לפי המדרגות של השנה שלו**, מעל ההכנסה שהייתה לנישום באותה שנה.

המנגנון עושה שלושה דברים לכל נספח שביקש פריסה:

1. **קורא** את שורות הפריסה שבנספח — לכל שנה: מה הייתה ההכנסה באותה שנה (קוד פעולה 97), ואיזה זיכוי משויך לה (קוד 98).
2. **מחלק** כל סל רווח ריאלי בשווה בין שנות הפריסה ושנת המכירה.
3. **מחשב מס** לכל שנה קודמת — את החלק הרגיל לפי מדרגות אותה שנה, ואת החלקים בשיעור קבוע לפי השיעור שלהם — מפחית את הזיכוי, וצובר את הכול ל־`SACH-MAS-MPRISA-TAV`.

## איפה זה יושב בתמונה הגדולה

```mermaid
graph TD
  KR["KLITAT-REVAHON · בעלות וקיזוז"] -->|"נפילה"| KP["KLITAT-PRISA"]
  KP --> Q{"PRISA-RH = 0 או 5?"}
  Q -->|"כן"| EX["EX-KLITAT-REVAHON · אין פריסה"]
  Q -->|"לא"| BP["BDIKAT-PRISA · לכל שורת פעולה · 97 / 98"]
  BP --> F{"FPRISA-TAV > 0?"}
  F -->|"לא"| EX
  F -->|"כן"| PH["PRISAT-HON · חלוקה ל־FPRISA + 1"]
  PH --> HM["HISHUV-MAS-PRISA · לכל שנה J = 1..FPRISA"]
  HM --> BR["HMP1 / HMP2 · מדרגות השנה"]
  BR --> SOF["SOF-HISHUV-BENAIM · שיעורים קבועים · זיכוי · צבירה"]
  SOF --> SUM["SACH-MAS-MPRISA-TAV → MISUI-HON"]
```

## מה נכנס ומה יוצא

- **נכנס:** `PRISA-RH` (בקשת פריסה בנספח); שורות הפעולה `PEULA-NIG-RH` / `TARICH-NIG-RH` / `SCHUM-NIG-RH`; סלי הרווח **אחרי** [הקיזוז](823-kizuz-hefsedim.md); `IN-SM` (שנת המס); `KOD-BAAL-MAHUTI-RH`, `ISKA-RH`, `HISHUV-HON-TAV`; וטבלאות קבועות בקוד: שיעורי המס לשנים 2017–2021 (`TAVLAT-MAS-PRISA`, שורה 2046) ותקרות המדרגות לשנים 2019–2021 (`TAVLAT-GOVA-HACH-19/20/21`, שורות 2064–2075).
- **יוצא (לכל נספח `I` ושנה `J`):** `FPRISA-TAV` (מספר שנות הפריסה); `SM-PRISA-TAV`, `HACH-PRISA-TAV`, `ZIK-PRISA-TAV`, `MAS-PRISA-TAV`; חלקי הרווח לשנה `HELEK-REALI-LPRISA-TAV`, `HELEK-REALI-25-LPRISA-TAV`, `HELEK-REALI-SHINUY-LPRISA-TAV`; וסך מס הפריסה `SACH-MAS-MPRISA-TAV`, ש־[MISUI-HON](822-misui-hon.md) קוראת.

## הקוד, מוסבר

**(א) שער הכניסה — `KLITAT-PRISA`.** בקשת פריסה 0 או 5 פירושה "אין פריסה":

`📄 SHSHAZ22-Karin.TXT · שורה 4311`

```cobol
KLITAT-PRISA.   MOVE 0 TO J.
    IF PRISA-RH (I-NIS) = 0 OR 5   GO TO EX-KLITAT-REVAHON.
    PERFORM BDIKAT-PRISA THRU EX-BDIKAT-PRISA
            VARYING S FROM 1 BY 1 UNTIL S > 20 OR PEULA-NIG-RH (I-NIS S) = SPACE.
    IF FPRISA-TAV (I) > 0
       PERFORM PRISAT-HON THRU EX-PRISAT-HON.
```

**(ב) קריאת שורות הפריסה — `BDIKAT-PRISA`.** מתוך כל השורות בנספח, רק 97 ו־98 מעניינות כאן:

`📄 SHSHAZ22-Karin.TXT · שורה 4406`

```cobol
IF PEULA-NIG-RH (I-NIS S) = '97'
   MOVE TARICH-NIG-RH (I-NIS S) TO SM-PRISA          ← שנת הפריסה
   COMPUTE J = IN-SM - SM-PRISA                       ← 2022 − 2021 = 1, 2022 − 2020 = 2, …
   ADD 1 TO FPRISA-TAV (I)                            ← סופרים שנות פריסה
   MOVE SM-PRISA TO SM-PRISA-TAV (I J)
   MOVE SCHUM-NIG-RH (I-NIS S) TO HACH-PRISA-TAV (I J).   ← ההכנסה באותה שנה
IF PEULA-NIG-RH (I-NIS S) = '98'
   … COMPUTE J = IN-SM - SM-PRISA
   MOVE SCHUM-NIG-RH (I-NIS S) TO ZIK-PRISA-TAV (I J).    ← הזיכוי של אותה שנה
```

- `J` הוא **המרחק בשנים** משנת המס: 1 = השנה הקודמת. כל המערכים של הפריסה מאונדקסים לפיו.
- `SM-PRISA` מוגדר `PIC 9(4)`, ו־`TARICH-NIG-RH` הוא `PIC 9(8)`. העברה מספרית שומרת את **ארבע הספרות הימניות**. לכן השדה חייב להכיל את השנה בסופו (`00002021`); אילו הכיל תאריך מלא `20210315`, "השנה" הייתה 0315. איך המערכת הקוראת ממלאת אותו — לא בדקנו.

**(ג) חלוקה שווה — `PRISAT-HON`.** טבלת השיעורים מועתקת למבנה העבודה, וכל סל ריאלי מחולק במספר שנות הפריסה **ועוד אחת** (שנת המכירה):

`📄 SHSHAZ22-Karin.TXT · שורה 4421`

```cobol
PRISAT-HON.  MOVE TAV-PRIS-94 TO TAV-MAS-PRISA.
PRIS-1.      COMPUTE HELEK-REALI-LPRISA-TAV (I)        = REVAH-REALI-TAV (I)        / (FPRISA-TAV (I) + 1).
             COMPUTE HELEK-REALI-25-LPRISA-TAV (I)     = REVAH-REALI-25-TAV (I)     / (FPRISA-TAV (I) + 1).
             COMPUTE HELEK-REALI-SHINUY-LPRISA-TAV (I) = REVAH-REALI-SHINUY-TAV (I) / (FPRISA-TAV (I) + 1).
PRIS-2.      PERFORM HISHUV-MAS-PRISA THRU EX-HISHUV-MAS-PRISA
                     VARYING J FROM 1 BY 1 UNTIL J > FPRISA-TAV (I).
```

כאן מחושב המס רק לשנים הקודמות. החלק של שנת המכירה עצמה נשאר לחישוב הרגיל של השנה (`MISUI-HON` קוראת את `FPRISA-TAV` ואת חלקי הרווח).

**(ד) המס לשנה אחת — החלק הרגיל "מעל" ההכנסה של אותה שנה.** קודם נבחרות תקרות המדרגות של השנה:

`📄 SHSHAZ22-Karin.TXT · שורה 4434`

```cobol
HISHUV-MAS-PRISA.
    MOVE 0 TO S.
    MOVE HELEK-REALI-LPRISA-TAV (I) TO W-HELEK-REALI.
**  IF J = 3  MOVE TAVLAT-GOVA-HACH-18 TO TAV-G-HACH.      ← השורה של השנה הקודמת, מוערת
    IF J = 3  MOVE TAVLAT-GOVA-HACH-19 TO TAV-G-HACH.
    IF J = 2  MOVE TAVLAT-GOVA-HACH-20 TO TAV-G-HACH.
    IF J = 1  MOVE TAVLAT-GOVA-HACH-21 TO TAV-G-HACH.
```

ואז שתי לולאות `GO TO` — `HMP1` מוצאת באיזו מדרגה נמצאת ההכנסה של אותה שנה, ו־`HMP2` "ממלאת" את חלק הרווח מעליה, מדרגה אחר מדרגה:

`📄 SHSHAZ22-Karin.TXT · שורה 4446`

```cobol
HMP1.  ADD 1 TO S.
       IF S > 9  GO TO SOF-HISHUV-BENAIM.
       IF HACH-PRISA-TAV (I J) > GOVA-HACH-TAV (S)  GO TO HMP1.   ← ההכנסה מעל המדרגה → למדרגה הבאה
       COMPUTE AVODA-RH = GOVA-HACH-TAV (S) - HACH-PRISA-TAV (I J).   ← כמה "מקום" נשאר במדרגה
HMP2.  IF W-HELEK-REALI NOT > AVODA-RH  GO TO SOF-HISHUV-BENAIM.       ← השארית נכנסת → לסיום
       COMPUTE MAS-PRISA-TAV (I J) = AVODA-RH * SHEUR-TAVMAS (J S) / 1000 + MAS-PRISA-TAV (I J).
       COMPUTE W-HELEK-REALI = W-HELEK-REALI - AVODA-RH.
       ADD 1 TO S.   COMPUTE S-M1 = S - 1.
       IF S > 9  GO TO SOF-HISHUV-BENAIM.
       COMPUTE AVODA-RH = GOVA-HACH-TAV (S) - GOVA-HACH-TAV (S-M1).       ← רוחב המדרגה הבאה
       GO TO HMP2.
```

הטבלאות עצמן קצרות: רק **שלוש מדרגות** בפועל — עד התקרה הראשונה 31%, עד השנייה 35%, ומעליה 47% (השיעורים נשמרים פי 1000: `310`, `350`, `470`). לשנת 2021, למשל, התקרות הן 241,680 ו־502,920. מעבר לכך כל המקומות הם `9999999.9`.

**(ה) סיום השנה — `SOF-HISHUV-BENAIM`.** השארית ממוסה בשיעור המדרגה שנמצאה, ואחר כך נוספים החלקים בשיעור קבוע ומופחת הזיכוי:

`📄 SHSHAZ22-Karin.TXT · שורה 4466`

```cobol
COMPUTE MAS-PRISA-TAV (I J) = W-HELEK-REALI * SHEUR-TAVMAS (J S) / 1000 + MAS-PRISA-TAV (I J).
IF (SM-PRISA-TAV (I J) < 2006) OR (HISHUV-HON-TAV (I) = 53)
   OR (KOD-BAAL-MAHUTI-RH (I) = 1 AND ISKA-RH (I) NOT = 50)
   OR (ISKA-RH (I) = 50 AND SM-PRISA-TAV (I J) < 2007)
   … + HELEK-REALI-25-LPRISA-TAV (I) * 25 / 100          ← מסלול 25%
ELSE
   … + HELEK-REALI-25-LPRISA-TAV (I) * 20 / 100          ← מסלול 20%
IF KOD-BAAL-MAHUTI-RH (I) = 1   … SHINUY * 30 / 100      ← בעל מניות מהותי
ELSE                            … SHINUY * 25 / 100
COMPUTE MAS-PRISA-TAV (I J) = MAS-PRISA-TAV (I J) - ZIK-PRISA-TAV (I J).
IF MAS-PRISA-TAV (I J) < 0  MOVE 0 TO MAS-PRISA-TAV (I J).            ← לא מתחת לאפס
ADD MAS-PRISA-TAV (I J) TO SACH-MAS-MPRISA-TAV (I).
```

**(ו) מה קורה בשנה רביעית ומעלה.** המבנה מאפשר עד **5** שנות פריסה (`OCCURS 5`), וטבלת השיעורים מכילה 5 שנים (2021–2017). אבל תקרות המדרגות נטענות רק ל־`J` = 1, 2, 3. כשהלולאה מגיעה ל־`J = 4` או 5, אף `IF` לא מתקיים, ו־`TAV-G-HACH` נשאר עם מה שנטען לפני כן — **תקרות 2019** — יחד עם שיעורי 2018 או 2017. [חלק 2](22-capital-gains.md) מתאר פריסה של "עד ארבע שנים ובכללן שנת המכירה" (כלומר עד 3 שנים קודמות); בגבולות האלה המנגנון עקבי. את ההתנהגות מעבר להם לא אימתנו בריצה.

## מה יישבר אם תשנו

- **עדכון שנתי — שלושה מקומות.** כשעוברים לשנת מס חדשה: (1) להוסיף שורת שיעורים חדשה בראש `TAVLAT-MAS-PRISA` (שורה 2046) ולהסיר את הישנה ביותר; (2) להוסיף טבלת תקרות לשנה החדשה; (3) להזיז את שלושת ה־`IF J = …` (שורות 4440–4445) לשמות החדשים. השורה המוערת `TAVLAT-GOVA-HACH-18` בשורה 4438 מראה שכך נעשה בעבר. החמצה של אחד מהם תמסה שנה לפי המדרגות או השיעורים של שנה אחרת.
- **`TAV-PRIS-94` הוא `X(170)`** — חמש שורות של 34 תווים. הוספת שורה שישית בלי להגדיל אותו תיחתך בשקט.
- **אין בדיקת טווח ל־`J`.** שנת פריסה שגויה (שנה עתידית, או יותר מ־5 שנים אחורה) תיתן `J` מחוץ ל־1..5 — וכתיבה מחוץ למערך. גם הלולאה מניחה שהשנים רצופות (1, 2, 3 …): פריסה ל־2021 ול־2019 בלבד תיתן `FPRISA-TAV = 2`, אבל הנתונים יישבו ב־`J` = 1 ו־3.
- **`FPRISA-TAV` ו־`SACH-MAS-MPRISA-TAV` נצברים (`ADD`) ואינם מאופסים כאן.** הם בטבלה `TAVLAT-ISKOT-HON` שמגיעה מהמערכת הקוראת; המנגנון מניח שהם מגיעים כאפס. `IPUS-PRISA` מאפסת רק את המערכים לפי שנה.
- **הלולאות `HMP1`/`HMP2` בנויות מ־`GO TO`.** שינוי מבנה הטבלאות (יותר מ־9 מדרגות) מחייב לעדכן את התנאים `S > 9`.
- **`S`** משמש כאן גם כמונה השורות של `BDIKAT-PRISA` וגם כמספר המדרגה ב־`HISHUV-MAS-PRISA`; זה בטוח רק כי השימושים רצים בזה אחר זה.

## קישורים

[חלק 2 §7](22-capital-gains.md#7-פריסת-רווח-הון) (הסיפור) · [KLITAT-REVAHON](821-klitat-revahon.md) (הנפילה אל המנגנון) · [קיזוז הפסדים](823-kizuz-hefsedim.md) (הסלים לפני החלוקה) · [MISUI-HON](822-misui-hon.md) (השימוש ב־`SACH-MAS-MPRISA-TAV`) · *[מילון מבני נתונים](74-data-structures.md)* (`TAVLAT-GOVA-HACH-19/20/21`).

<!-- nav:start -->

---

**הקודם:** [BAHUZ / IAHUZ / MAHUZ-MEMUZA — ממוצע משוקלל של הפטור משבח](825-ahuz-memuza.md) · [תוכן העניינים](../README.md#תוכן-העניינים) · **הבא:** [SIKUMHACH-SHAHAR + RIKUZREVAHON — כניסה לשלב ההכנות](830-sikumhach-shahar.md)

<!-- nav:end -->
