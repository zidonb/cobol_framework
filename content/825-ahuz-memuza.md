---
title: BAHUZ / IAHUZ / MAHUZ-MEMUZA — ממוצע משוקלל של הפטור משבח
level: רמה 4 · פסקה · רווחי הון
group: רמה 4 — פסקאות
order: 825
---

# `BAHUZ-MEMUZA` / `IAHUZ-MEMUZA` / `MAHUZ-MEMUZA` — ממוצע משוקלל של הפטור משבח

> **📍 מיקום בקוד**
> שלוש פסקאות תאומות, 13 שורות כל אחת: `BAHUZ-MEMUZA` (**4238–4252**), `IAHUZ-MEMUZA` (**4253–4267**), `MAHUZ-MEMUZA` (**4268–4282**).
> נקראות מ־[AZMAI-GV](820-azmai-gv.md), כל אחת בלולאה על כל הנספחים — אבל רק אם [REVAH-AFT-KIZUZH](824-revah-aft-kizuzh.md) מצאה לפחות נספח אחד מתאים (המתגים `BSW/ISW/MSW-YESH-PTOR-SHEV`).

## התפקיד — מה היא עושה ולמה

לכל נספח של מקרקעין יכול להיות **אחוז פטור משבח** משלו (`AHUZ-PTOR-SHEV`). בהמשך החישוב, בהטבת גיל 60 על רווח הון, התוכנית צריכה **אחוז פטור אחד** לכל אדם — לא אחוז לכל נספח. הפתרון: **ממוצע משוקלל**. כל נספח תורם את אחוז הפטור שלו, במשקל של חלקו ברווח הריאלי.

דוגמה: לנישום שני נספחים עם פטור — באחד רווח ריאלי 300,000 ו־40% פטור, בשני 100,000 ו־80% פטור. המשקלים: 75% ו־25%. הממוצע: 40 × 0.75 + 80 × 0.25 = **50%**. (נספח בלי פטור כלל אינו נכנס לחישוב — ראו (א).)

שלוש הפסקאות עושות בדיוק את אותו חישוב, לשלוש קבוצות: `B` — הנספחים של הרשום, `I` — של בן/בת הזוג, `M` — כל הנספחים של שניהם יחד.

## איפה זה יושב בתמונה הגדולה

```mermaid
graph TD
  RA["REVAH-AFT-KIZUZH · צוברים ומתגים"] --> AZ["AZMAI-GV"]
  AZ -->|"BSW = 1"| B["BAHUZ-MEMUZA · נספחי הרשום"]
  AZ -->|"ISW = 1"| I["IAHUZ-MEMUZA · נספחי בן/בת הזוג"]
  AZ -->|"MSW = 1"| M["MAHUZ-MEMUZA · כל הנספחים"]
  B --> BP["BAHUZ-MEMUZA-PTORSHEV"]
  I --> IP["IAHUZ-MEMUZA-PTORSHEV"]
  M --> MP["MAHUZ-MEMUZA-PTORSHEV"]
  BP --> G["הטבת גיל 60 על רווח הון · HEM-60P · HEM-60AP · HAN-GIL60BP"]
  IP --> G
  MP --> G
```

## מה נכנס ומה יוצא

- **נכנס:** לכל נספח — `AHUZ-PTOR-SHEV`, `SIMUN-RH-TAV`, `SHEUR-MAS-GAG-TAV`, ושלושת סלי הרווח הריאלי (`REVAH-REALI-TAV`, `REVAH-REALI-25-TAV`, `REVAH-REALI-SHINUY-TAV`); הצובר של הקבוצה מ־`REVAH-AFT-KIZUZH` (`BSAC/ISAC/MSAC-REV-REALI-PTORSHEV`).
- **יוצא:** לכל נספח — המשקל (`?AHUZ-HAC-SACH-HAC (I)`) והתרומה (`?AHUZ-MISHKAL (I)`); ולכל קבוצה — הממוצע `?AHUZ-MEMUZA-PTORSHEV` (`PIC 99V99`, באחוזים).

## הקוד, מוסבר

**(א) תנאי הכניסה — זהה לזה שבצבירה.** נספח משתתף רק אם יש לו פטור (`AHUZ-PTOR-SHEV > 0`), שיעור מס התקרה שלו 50, הוא שייך לקבוצה, והצובר של הקבוצה חיובי. כך מובטח שבדיוק אותם נספחים שנצברו ב־`REVAH-AFT-KIZUZH` נכנסים לממוצע.

**(ב) שלושה חישובים לכל נספח:**

`📄 SHSHAZ22-Karin.TXT · שורה 4238`

```cobol
BAHUZ-MEMUZA.
    IF AHUZ-PTOR-SHEV (I) > 0 AND SIMUN-RH-TAV (I) = 2
                          AND SHEUR-MAS-GAG-TAV (I) = 50
                          AND BSAC-REV-REALI-PTORSHEV > 0
       COMPUTE BAHUZ-HAC-SACH-HAC (I) ROUNDED =                 ← 1. משקל: חלק הנספח ברווח, באחוזים
           ((REVAH-REALI-TAV (I) + REVAH-REALI-25-TAV (I) + REVAH-REALI-SHINUY-TAV (I))
             / BSAC-REV-REALI-PTORSHEV) * 100
       COMPUTE BAHUZ-MISHKAL (I) ROUNDED =                      ← 2. תרומה: פטור × משקל
           (AHUZ-PTOR-SHEV (I) * BAHUZ-HAC-SACH-HAC (I)) / 100
       COMPUTE BAHUZ-MEMUZA-PTORSHEV ROUNDED =                  ← 3. הצטברות לממוצע
           BAHUZ-MEMUZA-PTORSHEV + BAHUZ-MISHKAL (I)
    END-IF.
```

`IAHUZ-MEMUZA` זהה, עם `SIMUN-RH-TAV = 3` ו־`ISAC-…`. `MAHUZ-MEMUZA` זהה **בלי** תנאי הבעלות, עם `MSAC-…`.

**(ג) עיגול בכל צעד.** כל אחד משלושת ה־`COMPUTE` מעוגל (`ROUNDED`) לשתי ספרות אחרי הנקודה. לכן הממוצע הסופי עלול לסטות מעט מחישוב מדויק — למשל שלושה נספחים במשקל שליש כל אחד יקבלו 33.33% כל אחד, וסכום המשקלים יהיה 99.99.

**(ד) איפה זה משמש.** בחישוב הטבת גיל 60 על רווח הון, ההטבה (`ZIK-GIL60P`) **מוקטנת בשיעור הפטור הממוצע** — הרי על החלק הפטור אין מס שממנו ייגרע:

`📄 SHSHAZ22-Karin.TXT · שורה 6161`

```cobol
HEM-60P.
    IF SW-GIL60-BI = 1
       COMPUTE ZIK-GIL60P ROUNDED = ZIK-GIL60P - (ZIK-GIL60P * BAHUZ-MEMUZA-PTORSHEV / 100)
    …  SW-GIL60-BI = 2 → IAHUZ-…
    …  SW-GIL60-BI = 3 → MAHUZ-… (או BAHUZ-… כש־SW-HACHKATAN-ISHA = 1)
```

אותו דפוס חוזר ב־`HEM-60AP` (שורה 6401) וב־`HAN-GIL60BP` (שורה 6469).

## מה יישבר אם תשנו

- **התנאי כאן חייב להיות זהה לתנאי הצבירה** ב־[REVAH-AFT-KIZUZH](824-revah-aft-kizuzh.md). אם רק אחד מהם ישתנה, המשקלים לא יסתכמו ל־100%, והממוצע יהיה שגוי בלי שום הודעה.
- **שלוש הפסקאות הן העתק.** תיקון באחת — בדקו את שתי האחרות.
- **`PIC 99V99`** — גם `AHUZ-PTOR-SHEV` וגם הממוצע מוגדרים כך, כלומר עד 99.99. פטור מלא של 100% אינו ניתן לייצוג בשדות האלה; אם ירצו לתמוך בו, צריך להרחיב את ההגדרות (ולבדוק את כל מי שקורא אותן), אחרת COBOL יחתוך את הספרה העליונה.
- **הסכומים לא מאופסים כאן.** `?AHUZ-MEMUZA-PTORSHEV` נצבר (`= … + …`) ונשען על האיפוס של `FLAGS-11` בפתיחה ([KLIT-I1](811-klit-i1.md)).

## קישורים

[חלק 2 §6.2](22-capital-gains.md#62-שגרות-הממוצע--bahuz-memuza-iahuz-memuza-mahuz-memuza) (הסיפור) · [REVAH-AFT-KIZUZH](824-revah-aft-kizuzh.md) (הצוברים והמתגים) · [AZMAI-GV](820-azmai-gv.md) · [חלק 4 §7](24-individual-engine.md#7-ההנחה-על-הכנסה-מיגיעה-אישית--befmas-sha-b--hishuv-hanacha) (הטבת גיל 60).

<!-- nav:start -->

---

**הקודם:** [REVAH-AFT-KIZUZH — הרווח אחרי הקיזוז ודירת מגורים](824-revah-aft-kizuzh.md) · [תוכן העניינים](../README.md#תוכן-העניינים) · **הבא:** [PRISAT-HON — פריסת רווח הון ומס לפי שנים קודמות](826-prisat-hon.md)

<!-- nav:end -->
