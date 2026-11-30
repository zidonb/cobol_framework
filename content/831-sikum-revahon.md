---
title: SIKUM-REVAHON — ריכוז רווחי ההון לפי בן זוג ושיעור
level: רמה 4 · פסקה · הכנות
group: רמה 4 — פסקאות
order: 831
---

# `SIKUM-REVAHON` — ריכוז רווחי ההון לפי בן זוג ושיעור מס

> **📍 מיקום בקוד**
> שורות **13476–13637** · 161 שורות · נקראת פעם אחת לכל נספח, מ־[RIKUZREVAHON](830-sikumhach-shahar.md) (`VARYING I … UNTIL I > BNISPACHIM`). פיזית היא יושבת ליד `MASROUT`, הרחק מהשלב שלה.

## התפקיד — מה היא עושה ולמה

בשלב רווחי ההון ([חלק 2](22-capital-gains.md)) כל נספח טופל לבד. מנועי החישוב צריכים משהו אחר: **סכום אחד לכל צירוף של "של מי" × "איזה מסלול מס"** — למשל "כל הרווח הריאלי במסלול 25% של הרשום". `SIKUM-REVAHON` עוברת על הנספחים ומוסיפה את הרווחים של כל אחד לצוברים המתאימים.

היא עושה בדרך עוד שני דברים קטנים:

- קובעת לכל נספח את המתג `SW-MAHUTI` ("בעל מניות מהותי"), ש־[MISUI-HON](822-misui-hon.md) משתמשת בו כדי לבחור בין שיעורים.
- צוברת את `SACH-REALI-LCHUL` — רווח ריאלי מסוגי עסקה מסוימים — שנכנס בהמשך לסכום `BTOTRAGIL` ב־[EZ-RIKUZHON](832-ez-rikuzhon.md).

## איפה זה יושב בתמונה הגדולה

```mermaid
graph TD
  RZ["RIKUZREVAHON · איפוס"] --> SR["SIKUM-REVAHON · נספח I"]
  SR --> MH["SW-MAHUTI (I)"]
  SR --> L["SACH-REALI-LCHUL"]
  SR --> P{"FPRISA-TAV (I) > 0 · יש פריסה?"}
  P -->|"כן"| A["חלק שנת המס → צוברי הבעלים · השאר → SACH-REALI-PARUS-…"]
  P -->|"לא"| B["כל הרווח → צוברי הבעלים · כולל חו״ל ו־35% / 20%"]
  A --> NEXT["הכנות · HEM-HACHANOT ושגרות ה־HIBUR"]
  B --> NEXT
  MH --> MIS["MISUI-HON · במנועים"]
```

## מה נכנס ומה יוצא

- **נכנס (לכל נספח `I`):** `SIMUN-RH-TAV` (2 רשום · 3 בן/בת זוג · 0 משותף); `HISHUV-HON-TAV`; `KOD-BAAL-MAHUTI-RH`; `FPRISA-TAV` וחלקי הפריסה `HELEK-…-LPRISA-TAV` (מ[הפריסה](826-prisat-hon.md)); סלי הרווח אחרי קיזוז (`REVAH-REALI-TAV`, `REVAH-REALI-25-TAV`, `REVAH-REALI-SHINUY-TAV`, רווחי חו״ל `-ERC`/`-ZAR`, `REVAH-REALI-30`); `SHEUR-MAS-GAG-TAV`; `KOD-24`.
- **יוצא:** `SW-MAHUTI (I)`; `SACH-REALI-LCHUL`; ועשרות הצוברים `SACH-…-RASHUM` / `-BZ` (או `-BENZUG`) / `-MESHUT`, כולל `SACH-REALI-PARUS-…`.

## הקוד, מוסבר

**(א) "בעל מניות מהותי".**

`📄 SHSHAZ22-Karin.TXT · שורה 13477`

```cobol
MOVE 0 TO SW-MAHUTI (I).
IF HISHUV-HON-TAV (I) = 60 OR 61 OR 63 OR 64 OR 65 OR 66 OR 53
   MOVE 1 TO SW-MAHUTI (I)
ELSE
   IF KOD-BAAL-MAHUTI-RH (I) = 1  MOVE 1 TO SW-MAHUTI (I)
   ELSE                           MOVE 0 TO SW-MAHUTI (I).
```

סוגי חישוב 53 ו־60, 61, 63–66 נחשבים "מהותי" גם בלי הסימון בנספח. (גם כאן, כמו בקיזוז, **62 אינו ברשימה**.) שימו לב שהפריסה ([826](826-prisat-hon.md)) רצה **לפני** השגרה הזו, ולכן היא בודקת את `KOD-BAAL-MAHUTI-RH` ישירות ולא את המתג.

**(ב) `SACH-REALI-LCHUL`.** רווח ריאלי (`REVAH-REALI-TAV`) של נספחים שסוג החישוב שלהם 50, 51, 52, 27, 77, 53 או 54, ושיעור מס התקרה שלהם 50, נצבר לסכום אחד — בלי קשר לבעלות. המשמעות העסקית של הקבוצה הזו לא אומתה; בקוד, הסכום משמש רק את `BTOTRAGIL` ב־[EZ-RIKUZHON](832-ez-rikuzhon.md), שדה שלא נקרא אחר כך.

**(ג) נספח עם פריסה — רק חלק שנת המס.**

`📄 SHSHAZ22-Karin.TXT · שורה 13496`

```cobol
IF FPRISA-TAV (I) > 0
   IF SIMUN-RH-TAV (I) = 3
      ADD HELEK-REALI-LPRISA-TAV (I)        TO SACH-REALI-BENZUG       ← החלק של שנת המס
      ADD HELEK-REALI-25-LPRISA-TAV (I)     TO SACH-25-REALI-BZ
      ADD HELEK-REALI-SHINUY-LPRISA-TAV (I) TO SACH-SHINUY-REALI-BZ
      COMPUTE SACH-REALI-PARUS-BZ = SACH-REALI-PARUS-BZ +
              (REVAH-REALI-TAV (I) - HELEK-REALI-LPRISA-TAV (I)) + …   ← כל השאר: מה שנפרס לשנים קודמות
   … אותו דבר ל־2 (RASHUM) ול־0 (MESHUT)
```

בנספח שנפרס, לשנת המס נכנס רק החלק שלה (`HELEK-…`), והיתרה — שמוסתה לפי השנים הקודמות ב[פריסה](826-prisat-hon.md) — נצברת בנפרד ב־`SACH-REALI-PARUS-…`, שמשמש בהמשך (בהכנות, בקנסות, בפטורים ועוד).

**(ד) נספח בלי פריסה — כל הרווח, לפי מסלולים.**

`📄 SHSHAZ22-Karin.TXT · שורה 13546`

```cobol
ELSE
   IF SIMUN-RH-TAV (I) = 3
      ADD REVAH-REALI-TAV (I)        TO SACH-REALI-BENZUG
      ADD REVAH-REALI-25-TAV (I)     TO SACH-25-REALI-BZ
      ADD REVAH-REALI-SHINUY-TAV (I) TO SACH-SHINUY-REALI-BZ
      IF HISHUV-HON-TAV (I) = 60 OR 61 OR 63 OR 64 OR 65 OR 66
         ADD REVAH-REALI-25-TAV (I) TO SACH-25-REALI-BZ-ERC              ← אותו סכום, לצובר נוסף
      ADD REVAH-REALI-20-ERC (I) TO SACH-20-REALI-BZ-ERC   … 15-ERC · 35-ERC · 20-ZAR · 30
      IF SHEUR-MAS-GAG-TAV (I) = 35            ADD REVAH-REALI-TAV (I) TO SACH-35-REALI-BZ
      IF SHEUR-MAS-GAG-TAV (I) = 20 AND KOD-24 (I) = 1
                                               ADD REVAH-REALI-TAV (I) TO SACH-20-REALI-BZ
   … אותו דבר ל־2 ול־0
```

שלושה דברים שכדאי לדעת:

- **סכום אחד, שני צוברים.** במקרים מסוימים אותו רווח נכנס **גם** לצובר הרגיל **וגם** לצובר מיוחד: `REVAH-REALI-25-TAV` גם ל־`SACH-25-REALI-…` וגם ל־`…-ERC` (בסוגים 60–66); `REVAH-REALI-TAV` גם ל־`SACH-REALI-…` וגם ל־`SACH-35-…` או `SACH-20-…`. ההנחה היא שמי שקורא את הצוברים יודע לא לספור פעמיים. **נבדק בשני מקומות:** ב־`GEMYAHID` (סכום `BNOWORK`, שורות 12274–12299) ובפטור הקצבה (`H-PTOR-KIZVA`, שורה 16164) נלקחים `SACH-REALI-MESHUT`, `SACH-25-REALI-MESHUT` וצוברי ה־`-ERC` של 15/35/20 — אבל **לא** `SACH-25-REALI-MESHUT-ERC`, `SACH-35-REALI-MESHUT` ו־`SACH-20-REALI-MESHUT`, שהם הכפולים. כלומר שם אין ספירה כפולה. המנוע המאוחד מאחד ומפרק את כולם יחד ([848](848-hishmesh-shahar.md)), כך שגם שם אין בעיה. שאר הקוראים ייבדקו עם שגרות העזר (86x).
- **בנספח עם פריסה, רווחי חו״ל לא נצברים.** הצוברים `-ERC`, `-ZAR`, `SACH-30-…`, `SACH-35-…` ו־`SACH-20-…` מתעדכנים רק בענף בלי פריסה. נספח שיש בו גם פריסה וגם רווח חו״ל יאבד את רווח החו״ל מהצוברים. ייתכן שצירוף כזה לא קורה בפועל — לא אומת.
- **שלוש העתקות.** כל ענף כתוב שלוש פעמים — לבעלות 3, 2 ו־0 — עם שמות קצת שונים (`BENZUG` / `BZ`). תיקון באחד דורש את השניים האחרים.

## מה יישבר אם תשנו

- **שלושת הענפים (2 / 3 / 0) חייבים להישאר זהים.** הבדל קטן ביניהם ייתן חישוב שונה לפי מי הבעלים.
- **צובר חדש** — צריך איפוס ב־[RIKUZREVAHON](830-sikumhach-shahar.md), תוספת כאן בשלושת הענפים, ובדרך כלל גם בענף הפריסה.
- **`SW-MAHUTI` נקבע כאן, אבל הפריסה רצה קודם.** אם מוסיפים סוג חישוב "מהותי" חדש, צריך לעדכן גם את התנאי ב־`SOF-HISHUV-BENAIM` ([826](826-prisat-hon.md)).
- **צוברים כפולים** — לפני שמשנים את מי שנכנס ל־`-ERC` או ל־`SACH-35-…`, בדקו ב*[אינדקס שדות](72-field-index.md)* איך המנועים משתמשים בשני הצוברים.

## קישורים

[חלק 3 §1](23-preparation.md#1-ריכוז-רווחי-ההון--sikumhach-shahar--rikuzrevahon) (הסיפור) · [RIKUZREVAHON](830-sikumhach-shahar.md) (מי קורא לה) · [פריסה](826-prisat-hon.md) (`HELEK-…`, `FPRISA-TAV`) · [MISUI-HON](822-misui-hon.md) (`SW-MAHUTI`) · [EZ-RIKUZHON](832-ez-rikuzhon.md) (`SACH-REALI-LCHUL`).

<!-- nav:start -->

---

**הקודם:** [SIKUMHACH-SHAHAR + RIKUZREVAHON — כניסה לשלב ההכנות](830-sikumhach-shahar.md) · [תוכן העניינים](../README.md#תוכן-העניינים) · **הבא:** [EZ-RIKUZHON — הפעלת ההכנות וסכומי ההכנסה](832-ez-rikuzhon.md)

<!-- nav:end -->
