---
title: SIKUMHACH-SHAHAR + RIKUZREVAHON — כניסה לשלב ההכנות
level: רמה 4 · פסקה · הכנות
group: רמה 4 — פסקאות
order: 830
---

# `SIKUMHACH-SHAHAR` + `RIKUZREVAHON` — הכניסה לשלב ההכנות

> **📍 מיקום בקוד**
> `SIKUMHACH-SHAHAR`: שורות **4494–4510** · נכנסים אליה מ־`GO TO SIKUMHACH-SHAHAR` בסוף [AZMAI-GV](820-azmai-gv.md).
> `RIKUZREVAHON`: שורות **4511–4556** · אין אליה `PERFORM` — נכנסים **בנפילה** מ־`SIKUMHACH-SHAHAR`, ובסופה נופלים ל־[EZ-RIKUZHON](832-ez-rikuzhon.md).

## התפקיד — מה היא עושה ולמה

אלה שתי הפסקאות הראשונות של שלב ההכנות ([חלק 3](23-preparation.md)), ויש להן שני תפקידים שונים מאוד:

1. **קיצור דרך לתיקים מיוחדים.** `SIKUMHACH-SHAHAR` בודקת את שדה הכותרת `IN-HANMAKA`. אם הוא 95 או 68, התיק **לא עובר בכלל** את ההכנות ואת מנועי החישוב: כמה סכומים מועתקים, והשליטה קופצת ישר לשלב הסיום, `HACOL`.
2. **איפוס וריכוז רווחי ההון.** לכל שאר התיקים, `RIKUZREVAHON` מאפסת כ־40 צוברים של רווח הון (לפי בן זוג ולפי שיעור מס), ואז מריצה את [SIKUM-REVAHON](831-sikum-revahon.md) על כל נספח, כדי למלא אותם.

## איפה זה יושב בתמונה הגדולה

```mermaid
graph TD
  AZ["AZMAI-GV · GO TO SIKUMHACH-SHAHAR"] --> SH["SIKUMHACH-SHAHAR"]
  SH --> Q{"IN-HANMAKA = 95 או 68?"}
  Q -->|"כן"| SHORT["העתקת סכומים · GO TO HACOL"]
  SHORT --> HC["HACOL · שלב הסיום · חלק 6"]
  Q -->|"לא · נפילה"| RZ["RIKUZREVAHON · איפוס צוברים"]
  RZ --> SR["SIKUM-REVAHON · לכל נספח"]
  SR -->|"נפילה"| EZ["EZ-RIKUZHON · הכנות וסכומי הכנסה"]
```

## מה נכנס ומה יוצא

- **נכנס:** `IN-HANMAKA` (שדה כותרת); `BHACHKAVIL`/`IHACHKAVIL`, `BHACHLOKAVIL`/`IHACHLOKAVIL` (מה־handlers של קודים 150/170 ו־151/171); `BNISPACHIM`.
- **יוצא, בקיצור הדרך:** `BTOTINCOME`, `ITOTINCOME` (ועותקי `-1`), `BMAS`, `IMAS`, `SACHMAS`, `MHBAS`; ושלוש קבוצות ההכנסה מאופסות.
- **יוצא, במסלול הרגיל:** כל צוברי רווח ההון `SACH-…-REALI-…` מאופסים ואז מתמלאים ב־`SIKUM-REVAHON`.

## הקוד, מוסבר

**(א) קיצור הדרך — `IN-HANMAKA` 95 או 68.**

`📄 SHSHAZ22-Karin.TXT · שורה 4494`

```cobol
SIKUMHACH-SHAHAR.
******       HANMAKA 95 - BAAL HACHNASA MEHUL.
******       14.9.2022 HANMKA 68          (הערה בעברית — השתבשה)
         IF IN-HANMAKA = 95 OR = 68
               MOVE BHACHKAVIL   TO BTOTINCOME BTOTINCOME-1
               MOVE IHACHKAVIL   TO ITOTINCOME ITOTINCOME-1
               MOVE BHACHLOKAVIL TO BMAS            ← סכום קוד 151 נכנס כ"מס" של הרשום
               MOVE IHACHLOKAVIL TO IMAS
               COMPUTE SACHMAS = BMAS + IMAS
               COMPUTE MHBAS   = BMAS + IMAS
               MOVE 0 TO BHACHKAVIL IHACHKAVIL BHACHLOKAVIL IHACHLOKAVIL
               GO TO HACOL.
```

- הקוד 68 נוסף ב־14.9.2022, לפי ההערה. 95 קיים מקודם; ההערה מתארת אותו כ־"BAAL HACHNASA MEHUL". את המשמעות העסקית של שני הקודים לא אימתנו.
- ההכנסה הכוללת של כל בן זוג היא **רק** הכנסת העסק (`?HACHKAVIL`), ושדה "המס" (`BMAS`, `IMAS`) מקבל את הסכום שנטען מקוד 151/171. כלומר בתיקים האלה הסכום בקוד 151 משמש כמס עצמו — כך עולה מהקוד; לא בדקנו את ההיגיון החשבונאי.
- כל השלבים שבדרך — ניכויים, פטורים, רווחי הון, מנועי החישוב — **מדולגים**. רווחי הון שנכנסו בתיק כזה לא ייספרו.

**(ב) איפוס הצוברים — `RIKUZREVAHON`.** `MOVE 0 TO …` אחד ארוך, על כל צוברי רווח ההון. הם בנויים בשלושה ממדים:

| ממד | ערכים בשמות השדות |
|---|---|
| **של מי** | `RASHUM` (רשום, בעלות 2) · `BZ` / `BENZUG` (בן/בת זוג, בעלות 3) · `MESHUT` (משותף, בעלות 0) |
| **איזה רווח** | `REALI` (רגיל) · `25` · `20` · `30` · `35` · `SHINUY` · `PARUS` (החלק שנפרס לשנים קודמות) · `NEHES-NEGEV-…` |
| **מקור** | בלי סיומת (ישראל) · `-ERC` · `-ZAR` (מסלולי חו״ל) |

`📄 SHSHAZ22-Karin.TXT · שורה 4511`

```cobol
RIKUZREVAHON.
     MOVE 0 TO SACH-REALI-RASHUM SACH-REALI-BENZUG SACH-REALI-MESHUT …
               SACH-25-REALI-RASHUM … SACH-20-REALI-MESHUT-ZAR …
               SACH-SHINUY-REALI-MESHUT SACH-REALI-LCHUL.
     PERFORM SIKUM-REVAHON THRU EX-SIKUM-REVAHON
             VARYING I FROM 1 BY 1 UNTIL I > BNISPACHIM.
```

שימו לב: בתוך רשימת ה־`MOVE` יש שורות מוערות (`*` בעמודה 7) — שמות של צוברים שכבר לא מאופסים כאן (למשל `SACH-10-REALI-…-ERC`, `SACH-15-REALI-…-ZAR`). COBOL מדלג על שורת הערה גם באמצע פקודה, כך שהרשימה ממשיכה בשורה הבאה.

**(ג) המשמעות של `MESHUT` כאן.** בצוברים האלה `MESHUT` פירושו **בעלות משותפת (0)**. זה שונה מ־`SACH-DIRAT-MEGORIM-MESHUT` שב[REVAH-AFT-KIZUZH](824-revah-aft-kizuzh.md), שצובר דווקא את נספחי **הרשום**. אל תסיקו את המשמעות מהשם.

## מה יישבר אם תשנו

- **צובר חדש לרווח הון** — חייב להיכנס לרשימת האיפוס כאן **וגם** ל־[SIKUM-REVAHON](831-sikum-revahon.md). הוא אמנם יושב באחת מקבוצות `FLAGS…` ומאופס בפתיחה, אבל האיפוס כאן קובע את נקודת ההתחלה של השלב.
- **הוספת קוד ל־`IN-HANMAKA = 95 OR = 68`** מוציאה תיקים שלמים מכל החישוב. שינוי כזה צריך אישור עסקי מפורש.
- **הנפילה.** בין `GO TO HACOL` לבין `RIKUZREVAHON` ובין סוף `RIKUZREVAHON` ל־`EZ-RIKUZHON` אין `GO TO`; הכנסת תווית או פסקה באמצע תשנה את הזרימה.
- **שורות מוערות בתוך `MOVE`** — עורך שימחק שורת `*` ויחזיר בטעות את שמה ללא `*` יאפס שוב צובר שמישהו הפסיק לאפס בכוונה.

## קישורים

[חלק 3 §1](23-preparation.md#1-ריכוז-רווחי-ההון--sikumhach-shahar--rikuzrevahon) (הסיפור) · [SIKUM-REVAHON](831-sikum-revahon.md) (מילוי הצוברים) · [EZ-RIKUZHON](832-ez-rikuzhon.md) (ההמשך) · [AZMAI-GV](820-azmai-gv.md) (מאיפה מגיעים) · [חלק 6](26-foreign-finalisation.md) (`HACOL`).

<!-- nav:start -->

---

**הקודם:** [PRISAT-HON — פריסת רווח הון ומס לפי שנים קודמות](826-prisat-hon.md) · [תוכן העניינים](../README.md#תוכן-העניינים) · **הבא:** [SIKUM-REVAHON — ריכוז רווחי ההון לפי בן זוג ושיעור](831-sikum-revahon.md)

<!-- nav:end -->
