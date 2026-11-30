---
title: RIKUZ / KIZUZ-HEFSEDIM-HON — ריכוז הפסדים וקיזוזם
level: רמה 4 · פסקה · רווחי הון
group: רמה 4 — פסקאות
order: 823
---

# `RIKUZ-HEFSEDIM-HON` + `KIZUZ-HEFSEDIM-HON` — ריכוז הפסדים וקיזוזם

> **📍 מיקום בקוד**
> `RIKUZ-HEFSEDIM-HON`: שורות **4344–4363** · נקראת מ־[KLITAT-REVAHON](821-klitat-revahon.md), פעם לכל שורת פעולה בנספח (`VARYING S … UNTIL S > 20 OR PEULA-NIG-RH = SPACE`).
> `KIZUZ-HEFSEDIM-HON`: שורות **4365–4404** · נקראת מ־`KLITAT-REVAHON`, פעם לכל נספח. בנויה כשרשרת של ארבע פסקאות שנופלות זו לתוך זו: `KIZUZ-HEFSEDIM-HON` → `KIZUZ-REALI-25` → `KIZUZ-REALI-SHINUY` → `KIZUZ-INF`.
> שתיהן רצות רק לנספחים שסוג העסקה שלהם (`ISKA-RH`) **אינו** 60, 61, 63, 64, 65 או 66.

## התפקיד — מה היא עושה ולמה

נספח רווח הון יכול לכלול, לצד הרווח, גם **שורות הפסד**. החוק מתיר לקזז הפסד מרווח — אבל רק מרווח **מאותו סוג**: הפסד ריאלי מול רווח ריאלי, הפסד אינפלציוני מול רווח אינפלציוני, וכן הלאה. לכן העבודה נעשית בשני צעדים:

1. **ריכוז** — `RIKUZ-HEFSEDIM-HON` עוברת על שורות הפעולה של הנספח, ולפי **קוד הפעולה** של כל שורה מוסיפה את הסכום לאחד מארבעה סלי הפסד.
2. **קיזוז** — `KIZUZ-HEFSEDIM-HON` מורידה כל סל הפסד מסל הרווח התואם באותו נספח. הרווח לא יורד מתחת לאפס.

## איפה זה יושב בתמונה הגדולה

```mermaid
graph TD
  KR["KLITAT-REVAHON · נספח I-NIS"] --> T{"ISKA-RH ב־60/61/63–66?"}
  T -->|"כן"| SKIP["ללא קיזוז"]
  T -->|"לא"| RZ["RIKUZ-HEFSEDIM-HON · לכל שורת פעולה"]
  RZ --> L1["HEFSED-REALI"]
  RZ --> L2["HEFSED-REALI-25"]
  RZ --> L3["HEFSED-REALI-SHINUY"]
  RZ --> L4["HEFSED-INF"]
  L1 --> KZ["KIZUZ · כל סל מול הרווח מאותו סוג"]
  L2 --> KZ
  L3 --> KZ
  L4 --> KZ
  KZ --> OUT["REVAH-…-TAV אחרי קיזוז → REVAH-AFT-KIZUZH"]
```

## מה נכנס ומה יוצא

- **נכנס:** שורות הפעולה של הנספח — `PEULA-NIG-RH (I-NIS S)` (קוד פעולה, שני תווים) ו־`SCHUM-NIG-RH (I-NIS S)` (סכום); סלי הרווח של הנספח מ־`TAVLAT-ISKOT-HON`: `REVAH-REALI-TAV`, `REVAH-REALI-25-TAV`, `REVAH-REALI-SHINUY-TAV`, `REVAH-INF-TAV`.
- **יוצא:** ארבעת סלי ההפסד לכל נספח (`HEFSED-REALI`, `HEFSED-REALI-25`, `HEFSED-REALI-SHINUY`, `HEFSED-INF`, בקבוצה `FLAGS-93`); ואותם ארבעה סלי רווח — **מעודכנים במקום**, אחרי הקיזוז.

## הקוד, מוסבר

**(א) ריכוז — לפי קוד הפעולה.** כל שורת פעולה נושאת קוד בן שני תווים. קבוצות הקודים קובעות לאיזה סל הולך הסכום:

`📄 SHSHAZ22-Karin.TXT · שורה 4344`

```cobol
IF PEULA-NIG-RH (I-NIS S) = ('72' OR '74' OR '76' OR '78')
   COMPUTE HEFSED-REALI (I-NIS) = HEFSED-REALI (I-NIS) + SCHUM-NIG-RH (I-NIS S).
IF PEULA-NIG-RH (I-NIS S) = ('85' OR '87' OR '83' OR '80')     → HEFSED-REALI-25
IF PEULA-NIG-RH (I-NIS S) = ('64' OR '66' OR '68')             → HEFSED-REALI-SHINUY
IF PEULA-NIG-RH (I-NIS S) = ('73' OR '77' OR '79')             → HEFSED-INF
IF PEULA-NIG-RH (I-NIS S) = '75'
   COMPUTE HEFSED-INF (I-NIS) ROUNDED =
           HEFSED-INF (I-NIS) + SCHUM-NIG-RH (I-NIS S) * 35 / 10.  ← ×3.5
```

| קודי פעולה | סל ההפסד | מקוזז מול |
|---|---|---|
| 72, 74, 76, 78 | `HEFSED-REALI` | `REVAH-REALI-TAV` |
| 80, 83, 85, 87 | `HEFSED-REALI-25` | `REVAH-REALI-25-TAV` |
| 64, 66, 68 | `HEFSED-REALI-SHINUY` | `REVAH-REALI-SHINUY-TAV` |
| 73, 77, 79 | `HEFSED-INF` | `REVAH-INF-TAV` |
| 75 | `HEFSED-INF`, **כפול 3.5** | `REVAH-INF-TAV` |

שורה עם קוד אחר (למשל 97/98 — שורות [פריסה](826-prisat-hon.md)) פשוט לא משפיעה כאן. ההכפלה ב־3.5 של קוד 75 היא כנראה המרה של הפסד מסוג אחד לשווי הפסד אינפלציוני; הסיבה העסקית לא אותרה בקוד ולא אומתה.

**(ב) קיזוז — שרשרת של ארבע פסקאות.** כל חוליה בודקת אם יש גם הפסד וגם רווח בסל שלה. אם לא — `GO TO` לחוליה הבאה. אם כן — מורידה, ו**נופלת** לחוליה הבאה:

`📄 SHSHAZ22-Karin.TXT · שורה 4365`

```cobol
KIZUZ-HEFSEDIM-HON.
    IF HEFSED-REALI (I) > 0 AND REVAH-REALI-TAV (I) > 0
         NEXT SENTENCE
    ELSE GO TO KIZUZ-REALI-25.                          ← אין מה לקזז → לחוליה הבאה
    IF HEFSED-REALI (I) > REVAH-REALI-TAV (I)
        MOVE 0 TO REVAH-REALI-TAV (I)                   ← ההפסד גדול מהרווח → הרווח מתאפס
    ELSE
        COMPUTE REVAH-REALI-TAV (I) = REVAH-REALI-TAV (I) - HEFSED-REALI (I).
KIZUZ-REALI-25.                                         ← נפילה: אותו דבר לסל 25
    …
KIZUZ-REALI-SHINUY.   …
KIZUZ-INF.            …
EX-K-HEFSEDIM-HON.  EXIT.
```

שלושה דברים שכדאי לדעת:

- **הקיזוז הוא בתוך הנספח בלבד.** סלי ההפסד מאונדקסים לפי הנספח (`I-NIS`), והקיזוז הוא מול הרווח של **אותו** נספח. הפסד בנספח אחד לא מקוזז כאן מרווח בנספח אחר.
- **יתרת הפסד נעלמת מהחישוב.** כשההפסד גדול מהרווח, הרווח מתאפס — אבל היתרה לא עוברת לסל אחר, וסל ההפסד עצמו לא מוקטן. בשלב הזה היא פשוט לא משמשת לשום דבר נוסף.
- **אינדקס כפול.** הריכוז כותב ל־`HEFSED-… (I-NIS)`, הקיזוז קורא `(I)`. זה עובד כי `KLITAT-REVAHON` מתחילה ב־`MOVE I-NIS TO I` (שורה 4291).

## מה יישבר אם תשנו

- **השרשרת נשענת על נפילה.** הוספת פסקה, תווית או `GO TO` בין `KIZUZ-HEFSEDIM-HON` ל־`EX-K-HEFSEDIM-HON` תדלג על חוליות או תריץ קוד לא צפוי. ה־`PERFORM` הוא `THRU EX-K-HEFSEDIM-HON` — כל מה שביניהם רץ.
- **קוד פעולה חדש להפסד** — צריך להיכנס לאחת מחמש הקבוצות ב־`RIKUZ-HEFSEDIM-HON`; אחרת ההפסד פשוט לא ייספר, בלי שום הודעה.
- **רשימת סוגי העסקה הפטורים** (60, 61, 63–66 — **62 אינו ברשימה**) נמצאת ב־`KLITAT-REVAHON` (שורה 4303). שינוי בה קובע אילו נספחים בכלל עוברים קיזוז.
- **שינוי הקיזוז לחוצה־נספחים** אינו "תיקון קטן": הסלים בנויים לפי נספח, ו־`REVAH-AFT-KIZUZH` ו־[MISUI-HON](822-misui-hon.md) מניחים שהרווח בכל נספח כבר נטו.
- **`S`** הוא גם מונה שורות הפעולה כאן וגם שדה עבודה בפסקאות אחרות (הניתוב בטעינה, הפריסה). אל תשנו אותו בתוך הריכוז.

## קישורים

[חלק 2 §4](22-capital-gains.md#4-הפסדים--ריכוז-ולאחריו-קיזוז) (הסיפור) · [KLITAT-REVAHON](821-klitat-revahon.md) (מי קורא לשתיהן) · [REVAH-AFT-KIZUZH](824-revah-aft-kizuzh.md) (מה קורה עם הרווח אחרי הקיזוז) · [AZMAI-GV](820-azmai-gv.md) · *[מילון מבני נתונים](74-data-structures.md)*.

<!-- nav:start -->

---

**הקודם:** [MISUI-HON — מיסוי רווחי הון](822-misui-hon.md) · [תוכן העניינים](../README.md#תוכן-העניינים) · **הבא:** [REVAH-AFT-KIZUZH — הרווח אחרי הקיזוז ודירת מגורים](824-revah-aft-kizuzh.md)

<!-- nav:end -->
