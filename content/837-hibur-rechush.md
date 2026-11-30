---
title: HIBUR-RECHUSH / SHTILA / SIDUR-SIMUN — שגרות העברת הרכוש
level: רמה 4 · משפחת פסקאות · הכנות
group: רמה 4 — פסקאות
order: 837
---

# שגרות העברת הרכוש — `HIBUR-RECHUSH-…`, `SHTILA-LMESHUTAF`, `IPUS-RASHUM`, `SIDUR-` / `HAFACHA-SIMUN-REVHON`

> **📍 מיקום בקוד**
> שש פסקאות, שורות **14881–15155**:
> `HIBUR-RECHUSH-RASHUM` (14881) · `IPUS-RASHUM` (14935) · `HIBUR-RECHUSH-BENZUG` (14955) · `SHTILA-LMESHUTAF` (15033) · `EX-HIBUR-BENZUG` (15084) · `SIDUR-SIMUN-REVHON` (15086) · `HAFACHA-SIMUN-REVHON` (15119).
> נקראות משלוש [הכנות המסלול](836-hachanot-maslulim.md); `SIDUR-SIMUN-REVHON` היא הנקראת ביותר (6 קריאות).

## התפקיד — מה היא עושה ולמה

אלה כלי העבודה של [הכנות המסלול](836-hachanot-maslulim.md). כל אחת עושה דבר אחד ופשוט, אבל הן תלויות זו בזו:

| שגרה | מה היא עושה |
|---|---|
| `HIBUR-RECHUSH-RASHUM` | **מוסיפה** כל שדה רכוש 2xx (של הרשום) לשדה ה־0xx/1xx המקביל (צד הרשום), ואז קוראת ל־`IPUS-RASHUM` ול־`SIDUR-SIMUN-REVHON` |
| `IPUS-RASHUM` | **מאפסת** את שדות ה־2xx — אחרי שהועברו |
| `HIBUR-RECHUSH-BENZUG` | **מוסיפה** כל שדה 0xx/1xx (משותף) לשדה ה־3xx המקביל (בן/בת הזוג), ומחשבת מחדש את `SIKUM-RECHUSH-BENZUG` |
| `SHTILA-LMESHUTAF` | **מעתיקה** (`MOVE`, לא `ADD`) כל שדה 2xx לשדה ה־0xx/1xx המקביל, ואז `IPUS-RASHUM` |
| `SIDUR-SIMUN-REVHON` | מספרת מחדש את בעלות נספחי רווח ההון: 2 → 0; וסוכמת לפי צד את הרווח האינפלציוני ואת "רווח ריאלי ליסף" |
| `HAFACHA-SIMUN-REVHON` | כמו `SIDUR`, אבל קודם 0 → 3 (המשותף לבן/בת הזוג), ואז 2 → 0 |

## איפה זה יושב בתמונה הגדולה

```mermaid
graph TD
  Y["HACHANOT-YAHID"] --> IP["IPUS-RASHUM"]
  Y --> SD["SIDUR-SIMUN-REVHON · 2→0"]
  N13["HACHANOT-NIFRAD · מקרים 1–3 / MEUHAD"] --> RR["HIBUR-RECHUSH-RASHUM · 2xx ‎+=‎ → 0xx"]
  RR --> IP
  RR --> SD
  N4a["NIFRAD · מקרה 4 · אין משותף"] --> SH["SHTILA-LMESHUTAF · 2xx ‎=‎ → 0xx"]
  N4a --> SD
  N4b["NIFRAD · מקרה 4 · יש משותף"] --> RB["HIBUR-RECHUSH-BENZUG · 0xx ‎+=‎ → 3xx"]
  RB -->|"נפילה עד EX-HIBUR-BENZUG"| SH
  SH --> IP
  N4b --> HF["HAFACHA-SIMUN-REVHON · 0→3, 2→0"]
  SD --> MH["MISUI-HON · השער לפי 0 / 3"]
  HF --> MH
```

## מה נכנס ומה יוצא

- **נכנס:** 43 צמדי שדות רכוש בכל שגרת העברה (שכירות, ריבית, דיבידנדים, חלוקות, דירות, אנרגיה, מילואים, וכל צוברי רווח ההון — `SACH-…-RASHUM` / `-MESHUT` / `-BZ`); `SIMUN-RH-TAV (I)`, `REVAH-INF-TAV (I)`, `ISKA-RH (I)`, `RARAL-LYESEF-TAV (I)` לכל נספח.
- **יוצא:** שדות הרכוש אחרי ההעברה; `SIMUN-RH-TAV` ממוספר מחדש; `NISPACHIM-B` / `NISPACHIM-I` (מספר נספחים לכל צד); `SACH-INF-MESHUT` / `SACH-INF-BENZUG`; `SACH-RARAL-LYESEF-MESHUT` / `-BZ`.

## הקוד, מוסבר

**(א) העברה = `ADD` ואז איפוס.** הדפוס של `HIBUR-RECHUSH-RASHUM` (ושל `HACHANOT-YAHID`, שזהה לה):

`📄 SHSHAZ22-Karin.TXT · שורה 14881`

```cobol
HIBUR-RECHUSH-RASHUM.
    ADD HACBAIT-201 TO EZ-NEHES059.          ← שכירות (רשום) → שכירות (צד הרשום)
    ADD HACRIB-203  TO EZ-RIBIT267.
    ADD HACDIV-211  TO BDIVIDEND.
    …
    ADD SACH-REALI-RASHUM TO SACH-REALI-MESHUT.     ← גם רווחי ההון
    ADD SACH-REALI-PARUS-RASHUM TO SACH-REALI-PARUS-MESHUT.
    PERFORM IPUS-RASHUM.                     ← איפוס ה־2xx
    PERFORM SIDUR-SIMUN-REVHON.              ← מספור מחדש של הנספחים
```

`IPUS-RASHUM` מאפסת רק **חלק** מה־2xx: 13 שדות שמועברים (רוב הריבית והדיבידנדים מ־2xx, כמו `HACHRIB10-216`, `HACHDIV30-212`, `HALUKA352`) **אינם** מאופסים. בדקנו — אף פסקה לא קוראת אותם אחרי ההעברה, ולכן אין היום ספירה כפולה. וההפך: `NEHES-NEGEV-RASHUM` מאופס אף שאינו מועבר.

**(ב) העברה ע״י דריסה — `SHTILA-LMESHUTAF`.** אותם 43 צמדים, אבל ב־`MOVE`: שדה ה־0xx/1xx **מקבל** את ערך ה־2xx במקום להוסיף לו. זה נכון רק כשמשהו אחר כבר טיפל במה שהיה בשדות ה־0xx/1xx:

- במקרה 4 **בלי** משותף — הסכום שלהם (`SIKUM-RECHUSH-MESHUT`) הוא 0, אז הדריסה לא מוחקת דבר.
- במקרה 4 **עם** משותף — `HIBUR-RECHUSH-BENZUG` כבר **הוסיפה** אותם לבן/בת הזוג, ואז הדריסה מוחקת אותם מצד הרשום ושמה שם את רכוש הרשום. כך הרכוש המשותף "עובר" ולא "מועתק".

**(ג) הנפילה שמחברת ביניהן.**

`📄 SHSHAZ22-Karin.TXT · שורה 14955`

```cobol
HIBUR-RECHUSH-BENZUG.
    ADD EZ-NEHES059 TO HACBAIT-301.   …   ADD SACH-REALI-PARUS-MESHUT TO SACH-REALI-PARUS-BZ.
    COMPUTE SIKUM-RECHUSH-BENZUG = HACBAIT-301 + … .
SHTILA-LMESHUTAF.                    ← אין EXIT לפניה — הביצוע ממשיך לכאן
    MOVE HACBAIT-201 TO EZ-NEHES059.   …
    PERFORM IPUS-RASHUM.
EX-HIBUR-BENZUG.
    EXIT.
```

`PERFORM HIBUR-RECHUSH-BENZUG THRU EX-HIBUR-BENZUG` מריץ **את שתיהן**. `PERFORM SHTILA-LMESHUTAF THRU EX-HIBUR-BENZUG` מריץ רק את השנייה. זה מה שהופך את (ב) לנכון — וזה גם המקום הכי שביר במנגנון.

בדקנו את ארבע רשימות הצמדים מול זו: `HIBUR-RECHUSH-RASHUM`, `HACHANOT-YAHID` ו־`SHTILA-LMESHUTAF` מעבירות אותם 43 צמדים בדיוק, וכל שדה ש־`HIBUR-RECHUSH-BENZUG` מעבירה לבן/בת הזוג נדרס ב־`SHTILA-LMESHUTAF` — אין שדה שנשאר בשני הצדדים ואין שדה שנמחק בלי העברה.

**(ד) מספור הבעלות מחדש.**

`📄 SHSHAZ22-Karin.TXT · שורה 15086`

```cobol
SIDUR-SIMUN-REVHON.
    MOVE 0 TO SACH-INF-MESHUT SACH-INF-BENZUG.   MOVE 0 TO SACH-RARAL-LYESEF-MESHUT SACH-RARAL-LYESEF-BZ.
    PERFORM VARYING I FROM 1 BY 1 UNTIL I > BNISPACHIM
        IF SIMUN-RH-TAV (I) = 2   MOVE 0 TO SIMUN-RH-TAV (I).             ← הרשום מצטרף ל"0"
        IF SIMUN-RH-TAV (I) = 0   ADD 1 TO NISPACHIM-B
                                  ADD REVAH-INF-TAV (I) TO SACH-INF-MESHUT …
        IF SIMUN-RH-TAV (I) = 3   ADD 1 TO NISPACHIM-I
                                  ADD REVAH-INF-TAV (I) TO SACH-INF-BENZUG …
    END-PERFORM.
    IF SACH-RARAL-LYESEF-MESHUT > SACH-INF-MESHUT  MOVE SACH-INF-MESHUT TO SACH-RARAL-LYESEF-MESHUT.
    …
HAFACHA-SIMUN-REVHON.
    …  IF SIMUN-RH-TAV (I) = 0   MOVE 3 TO SIMUN-RH-TAV (I).               ← המשותף עובר לבן/בת הזוג
       IF SIMUN-RH-TAV (I) = 2   MOVE 0 TO SIMUN-RH-TAV (I).
    …  (אותו המשך)
```

- **מכאן והלאה בעלות הנספח מקבלת משמעות חדשה:** 0 = **צד הרשום** (הרשום, ולעתים גם המשותף), 3 = צד בן/בת הזוג. אין יותר 2. [MISUI-HON](822-misui-hon.md) בודקת את הקודים החדשים.
- הקוד משנה את `SIMUN-RH-TAV` **במקום**. כל פסקה שרצה **לפני** ההכנות ([824](824-revah-aft-kizuzh.md), [825](825-ahuz-memuza.md), [831](831-sikum-revahon.md)) רואה את הקודים המקוריים; כל מה שרץ **אחרי** — את החדשים.
- הלולאה פתוחה (`PERFORM VARYING … END-PERFORM`), כך שגם `SIDUR` וגם `HAFACHA` משתמשות ב־`I` — שדה עבודה משותף לכל התוכנית.
- `RARAL-LYESEF-TAV` (רק לסוג עסקה 27) נצבר לפי צד ומוגבל לרווח האינפלציוני של אותו צד. השם מרמז על בסיס למס יסף; השימוש ב־`MATAN-KNASOT` ו־`SANK1-2`.

## מה יישבר אם תשנו

- **סדר הפסקאות בקובץ הוא חלק מהלוגיקה.** `SHTILA-LMESHUTAF` חייבת לשבת מיד אחרי `HIBUR-RECHUSH-BENZUG` ולפני `EX-HIBUR-BENZUG`. תווית או פסקה חדשה ביניהן תשנה את מקרה 4.
- **`MOVE` מול `ADD`.** החלפת `MOVE` ב־`ADD` ב־`SHTILA` (או להפך) תספור את הרכוש המשותף פעמיים — או תמחק אותו.
- **שדה רכוש חדש** צריך להיכנס לארבע רשימות הצמדים (`HIBUR-RECHUSH-RASHUM`, `HACHANOT-YAHID`, `HIBUR-RECHUSH-BENZUG`, `SHTILA-LMESHUTAF`), ל־`IPUS-RASHUM`, ולסכומים ב־[HEM-HACHANOT](835-hem-hachanot.md) וב־`HIBUR-RECHUSH-BENZUG`.
- **קודי הבעלות.** קוד שמשווה `SIMUN-RH-TAV` ל־2 אחרי ההכנות לא ימצא אף נספח. בדקו באיזה צד של ההכנות הקוד שלכם רץ.
- **13 שדות 2xx שלא מאופסים** — לא לקרוא אותם אחרי ההכנות; אם צריך — להוסיף אותם ל־`IPUS-RASHUM`.

## קישורים

[הכנות המסלול](836-hachanot-maslulim.md) (מי משתמש בשגרות ומתי) · [HEM-HACHANOT](835-hem-hachanot.md) (משפחות הקודים) · [MISUI-HON](822-misui-hon.md) (השער לפי הקודים החדשים) · [SIKUM-REVAHON](831-sikum-revahon.md) (מאיפה צוברי רווח ההון) · *[מדריך שינוי](73-change-guide.md)*.

<!-- nav:start -->

---

**הקודם:** [HACHANOT-YAHID / NIFRAD / MEUHAD — שלוש הכנות המסלול](836-hachanot-maslulim.md) · [תוכן העניינים](../README.md#תוכן-העניינים) · **הבא:** [HISHUV-PTORIM — פטורים על ריבית מפקדונות](838-hishuv-ptorim.md)

<!-- nav:end -->
