---
title: שגרות הסיכום — SICUM-MAS, SIKUMMAS, MASHON-TELEM ועוד
level: רמה 4 · משפחה · שגרות עזר
group: רמה 4 — פסקאות
order: 868
---

# שגרות הסיכום של המנועים

> **📍 מיקום בקוד**
> שמונה שגרות קטנות שכל מנוע קורא להן, בדרך כלל לפי אותו סדר:
> `IPUS-TABMAS` (13735), `TABMAS-LHD` (13737), `SICUM-MAS` (15597), `MAS-REGILIM` (15610), `SIKUMMAS` / `SIKUMMASSF` (15632 / 15637), `MASHON-TELEM` / `SOF-MASHON` (15640 / 15660), `SIKUM-BZIK-PRISA` / `SIKUM-IZIK-PRISA` (15753 / 15738), `BTIPUL-053-ZIK` / `ITIPUL-053-ZIK` (17665 / 17693).

## התפקיד — מה היא עושה ולמה

כל המנועים מנהלים את המס בטבלה של 21 שורות (`MASTABB1`, [843](843-masrout.md)). השגרות כאן מאפסות אותה, רושמות אותה ביומן, וסוכמות ממנה סכומים שונים — לפני הזיכויים ואחריהם. בנוסף, שתיים מטפלות בסוגיות נקודתיות: נקודות זיכוי שלא נוצלו, והכנסה מקוד 053.

## איפה זה יושב בתמונה הגדולה

```mermaid
graph TD
  I["IPUS-TABMAS × 21 · איפוס"] --> M["MASROUT · MISUI-HON"]
  M --> T["TABMAS-LHD × 22 · יומן 601–637"]
  T --> S1["SICUM-MAS · MASLIFZIK = סכום לפני זיכויים"]
  S1 --> R["MAS-REGILIM · המס על ההכנסה הרגילה"]
  R --> H["HAFHET · זיכויים"]
  H --> MH["MASHON-TELEM × 14 · מס לכל נספח · MASHON"]
  MH --> SK["SIKUMMAS × 21 · BMAS = סכום אחרי זיכויים"]
  SK --> P["SIKUM-BZIK-PRISA · נקודות שלא נוצלו"]
  P --> T53["BTIPUL-053-ZIK · אם יש קוד 053"]
```

## מה נכנס ומה יוצא

| שגרה | נכנס | יוצא | נקראת |
|---|---|---|---|
| `IPUS-TABMAS` | `I28` | `MASMIGB`, `MASTABB`, `MASTABB1` של שורה `I28` = 0 | 5 (לולאה 1–21) |
| `TABMAS-LHD` | `MASTABB1 (I-TAB)`, `SW-TAB`, `SW-TAB-NEW` | שורת יומן לכל שורה שאינה 0 | 4 (לולאה 1–22) |
| `SICUM-MAS` | `MASTABB1 (1…21)` | `MASLIFZIK` | 5 |
| `MAS-REGILIM` | `MASTABB1 (1, 19, 20)` | `MASREGILIM` | 4 |
| `SIKUMMAS` | `MASTABB1 (I)` | `T2` += | 4 (לולאה 1–21) |
| `MASHON-TELEM` | `MASTABB1 (J)`, `MAS-SOFI-TAV (I)` | `MAS-SOFI-TAV (I)`, `MAS-SOFI-LIFZIK-TAV (I)`, `MASHON` | 4 (לולאה 1–14) |
| `SIKUM-BZIK-PRISA` | `BMAS`, `BMASLIFZIK`, `BTOTZIK`, `BTOTZIK-NEK` | `BZIK-PRISA` | 3 (+1 ל־`I`) |
| `BTIPUL-053-ZIK` | `BHACHMUGBAL`, `BNEK-ZIK-053`, `BMASAFTZIK-053` | **`BMAS`** (נדרס), `BZIK-NUZAL-053`, `BZIK-PRISA` | 3 (+1 ל־`I`) |

## הקוד, מוסבר

**(א) `IPUS-TABMAS` ו־`TABMAS-LHD`.** הראשונה מאפסת שורה אחת; קוראים לה בלולאה 1–21 לפני `MASROUT`. השנייה רושמת שורה ביומן — הקוד הוא `SW-TAB + I-TAB` (שורות 1–7), `SW-TAB-NEW + I-TAB − 8` (8–15), `SW-TAB + I-TAB − 8` (16 ומעלה). הלולאה רצה עד 22, אבל שורה 22 תמיד אפס. פירוט הקודים: [843](843-masrout.md) (ו), [נספח ב׳](91-appendix-output-codes.md).

**(ב) לפני ואחרי זיכויים.**

`📄 SHSHAZ22-Karin.TXT · שורה 15597`

```cobol
SICUM-MAS.   MOVE 0 TO MASLIFZIK.
             PERFORM VARYING I28 FROM 1 BY 1 UNTIL I28 > 21
                 ADD MASTABB1 (I28) TO MASLIFZIK                ← לפני HAFHET
…
SIKUMMAS.    ADD MASTABB1 (I) TO T2.                            ← אחרי HAFHET, בלולאה חיצונית
```

אותו סכום, בשני זמנים: `MASLIFZIK` ("מס לפני זיכוי") ו־`BMAS`.

**(ג) `MAS-REGILIM` — המס על ההכנסה הרגילה.** שורה 1, ועוד שורה 19 אם יש `BHACHMEHKAR` / `IHACHMEHKAR`, ועוד שורה 20 אם יש הכנסה חקלאית. זה הבסיס להגבלת ארבעה זיכויים ([846](846-matan-knasot.md) (ד)).

**(ד) `MASHON-TELEM` — המס לכל נספח.**

`📄 SHSHAZ22-Karin.TXT · שורה 15641`

```cobol
IF SW-NIFRAD = 1 AND SIMUN-RH-TAV (I) NOT = 0   GO TO SOF-MASHON.
IF SW-NIFRAD = 2 AND SIMUN-RH-TAV (I) NOT = 3   GO TO SOF-MASHON.
MOVE MAS-SOFI-TAV (I) TO MAS-SOFI-LIFZIK-TAV (I).                ← לפני זיכויים
IF MASTABB1 (J) < MAS-SOFI-TAV (I)   MOVE MASTABB1 (J) TO MAS-SOFI-TAV (I).   ← אחרי
IF HISHUV-HON-TAV (I) NOT = 60, 61, 63, 64, 53, 54   COMPUTE MASHON = MASHON + MASTABB1 (J).
SUBTRACT 1 FROM J.
```

אותו כיוון של `J` (מ־15 ומטה) ואותו דילוג בעלות בלי הורדת `J` כמו ב־`MISUI-HON` — כך שכל נספח מוצא את השורה שלו.

**(ה) `SIKUM-BZIK-PRISA` — נקודות שלא נוצלו.** רק כשהמס יצא 0: `BZIK-PRISA` = הזיכויים פחות המס לפני זיכויים, ולא יותר מנקודות הזיכוי (`BTOTZIK-NEK`). זה שדה **פלט** (בתוך `RESHUMA`) — לא חוזר לחישוב.

**(ו) `BTIPUL-053-ZIK` — קוד 053.**

`📄 SHSHAZ22-Karin.TXT · שורה 17666`

```cobol
COMPUTE BMASAFTZIK-053 = BMASAFTZIK-053 + BNEK-ZIK-053.          ← מחזיר את נקודות התושב והאישה
COMPUTE BMAS-053 ROUNDED = BHACHMUGBAL * 0.35.
IF BMAS-053 > BNEK-ZIK-053
   … BMASAFTZIK-053 += BMAS-053 − BNEK-ZIK-053   (הנקודות נוצלו כולן נגד 053)
ELSE
   … BMASAFTZIK-053 −= הנקודות שנשארו          (חלק מהנקודות נוצל)
SUBTRACT BZIK-NUZAL-053 FROM BZIK-PRISA.
MOVE BMASAFTZIK-053 TO BMAS.                                      ← דורס
```

ההכנסה מקוד 053 ממוסה ב־35%, ונגדה מותר לנצל **רק** את נקודות התושב והאישה (`BNEK-ZIK-053`, [844](844-zik-family.md)). בשביל זה השגרה "מחזירה" את הנקודות האלה למס ומחשבת מחדש — ו**דורסת את `BMAS`**. שימו לב שהיא משתמשת ב־`BMASAFTZIK-053`, שחושב **לפני** `HAFHET` (`BMASLIFZIK − S-WORK-10`, שורה 6808), ולא ב־`BMAS` שחושב אחרי.

## מה יישבר אם תשנו

- **`MASTABB1` נסכם בכמה מקומות** — `SICUM-MAS`, `SIKUMMAS`, `MAS-REGILIM`, `MASHON-TELEM`, `HISHUV-MAS-LCHUL` ([851](851-hishuv-zikchul.md)). שורה חדשה בטבלה (22) תיכנס לחלק מהם ולא לאחרים.
- **`MAS-REGILIM` בוחר שורות לפי סוג הכנסה** (19 = מחקר, 20 = חקלאות). שינוי במבנה השכבות ([842](842-bef-b-sha.md)) מחייב לעדכן כאן.
- **`BTIPUL-053-ZIK` דורסת את `BMAS`** — כל תוספת ל־`BMAS` לפניה הולכת לאיבוד כשיש קוד 053 ([846](846-matan-knasot.md)).
- **רשימת הסוגים שלא נכנסים ל־`MASHON`** (53, 54, 60, 61, 63, 64) חוזרת גם ב־`SACH-MAS-REVHON-TELEM` וב־`TIKUN-TELEM-HON-CHUL` ([851](851-hishuv-zikchul.md)) — בגרסאות קצת שונות (54 לא תמיד ברשימה).

## קישורים

[MASROUT](843-masrout.md) · [MATAN-KNASOT / HAFHET](846-matan-knasot.md) · [MISUI-HON](822-misui-hon.md) · [ZIK…](844-zik-family.md) (`BNEK-ZIK-053`) · [HISHUV-ZIKCHUL](851-hishuv-zikchul.md) · [נספח ב׳](91-appendix-output-codes.md) · *[מדריך שינוי](73-change-guide.md)*.

<!-- nav:start -->

---

**הקודם:** [HACH-LHD-RECHUSH / HACH-LHD-CHUL — רישום רכוש וחו״ל ביומן](867-hach-lhd-rechush.md) · [תוכן העניינים](../README.md#תוכן-העניינים) · **הבא:** [נספח א׳ — מילון קודי שדות](90-appendix-field-codes.md)

<!-- nav:end -->
