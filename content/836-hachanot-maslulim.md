---
title: HACHANOT-YAHID / NIFRAD / MEUHAD — שלוש הכנות המסלול
level: רמה 4 · פסקה · הכנות
group: רמה 4 — פסקאות
order: 836
---

# `HACHANOT-YAHID` / `HACHANOT-NIFRAD` / `HACHANOT-MEUHAD` — שלוש הכנות המסלול

> **📍 מיקום בקוד**
> `HACHANOT-NIFRAD`: שורות **14802–14850** (כולל `NX-HACHANOT-NIFRAD`, 14842) · נקראת מ־[HEM-HACHANOT](835-hem-hachanot.md) בשני מקומות.
> `HACHANOT-MEUHAD`: שורות **14851–14880** · נקראת מ־`HEM-HACHANOT` לתיקי מאוחד (2, 7).
> `HACHANOT-YAHID`: שורות **15434–15490** · נקראת מ־`HEM-HACHANOT` לתיקי יחיד ותושב חוץ.
> שלושתן משתמשות ב[שגרות ההעברה](837-hibur-rechush.md) (`HIBUR-RECHUSH-…`, `SHTILA-LMESHUTAF`, `IPUS-RASHUM`, `SIDUR-` / `HAFACHA-SIMUN-REVHON`).

## התפקיד — מה היא עושה ולמה

הכנסה **מיגיעה אישית** (שכר, עסק) תמיד שייכת למי שהרוויח אותה. הכנסה **מרכוש** (שכירות, ריבית, דיבידנד, רווחי הון) היא סיפור אחר: חלקה רשום על שם אחד מבני הזוג, וחלקה **משותף**, והחישוב צריך לייחס כל שקל לצד אחד. שלוש הפסקאות האלה מבצעות את הייחוס, כל אחת לפי המסלול שנבחר ב־[HEM-HACHANOT](835-hem-hachanot.md):

- **יחיד** — כל הרכוש של הרשום והמשותף הולך לצד הרשום.
- **נפרד** — המשותף הולך ל**בן הזוג שהכנסתו מיגיעה אישית גבוהה יותר** (בתיקו — לרשום); הרכוש הפרטי של כל אחד נשאר אצלו.
- **מאוחד** — תלוי בשאלה אם לבן/בת הזוג יש רכוש משלו (ראו (ג)).

"צד הרשום" כאן הוא שדות ה־0xx/1xx (`EZ-NEHES059`, `BMAFT`, `SACH-REALI-MESHUT` …), שהמנועים קוראים כרכוש של `B`; "צד בן/בת הזוג" הוא שדות ה־3xx. שדות ה־2xx (הרכוש הרשום על שם הרשום בטופס) מתרוקנים לתוך צד הרשום. פירוט המשפחות: [HEM-HACHANOT](835-hem-hachanot.md) (ב).

## איפה זה יושב בתמונה הגדולה

```mermaid
graph TD
  HH["HEM-HACHANOT · בחירת מסלול"] --> Y["HACHANOT-YAHID · 2xx ← לצד הרשום"]
  HH --> M["HACHANOT-MEUHAD"]
  HH --> N["HACHANOT-NIFRAD"]
  M -->|"לבן/בת הזוג יש רכוש"| MI["יגיעה אישית של I ← לרשום · SW-NIFRAD = 1"]
  MI --> N
  M -->|"אין"| MR["HIBUR-RECHUSH-RASHUM"]
  N --> C{"של מי היגיעה האישית גבוהה יותר?"}
  C -->|"הרשום / שווה / שניהם 0"| R["HIBUR-RECHUSH-RASHUM · COD-HIBUR 1/2/3"]
  C -->|"בן/בת הזוג"| B["HIBUR-RECHUSH-BENZUG + SHTILA · משותף ← בן/בת הזוג · COD-HIBUR 4"]
  R --> NX["NX-HACHANOT-NIFRAD · BHACHNEHES · BRIBIT · IHACHNEHES · IRIBIT"]
  B --> NX
```

## מה נכנס ומה יוצא

- **נכנס:** `SIKUM-HACHISHI-RASHUM` / `-BENZUG` (יגיעה אישית); `SIKUM-RECHUSH-RASHUM` / `-BENZUG` / `-MESHUT` (רכוש לפי משפחה); כל שדות הרכוש 0xx/1xx, 2xx, 3xx; שדות היגיעה האישית של `I` (במאוחד).
- **יוצא:** שדות הרכוש אחרי הייחוס; `SIMUN-RH-TAV` ממוספר מחדש ([837](837-hibur-rechush.md)); `COD-HIBUR` (שדה בכותרת השומה שחוזרת למערכת הקוראת — 1 עד 4, איזה ייחוס בוצע); `SW-NIFRAD` (במאוחד); `BHACHNEHES`, `BRIBIT`, `IHACHNEHES`, `IRIBIT`.

## הקוד, מוסבר

**(א) יחיד — `HACHANOT-YAHID`.** כל שדה 2xx מתווסף לשדה ה־0xx/1xx המקביל לו (43 צמדים), ואז `IPUS-RASHUM` מאפסת את ה־2xx, ו־`SIDUR-SIMUN-REVHON` מספרת מחדש את בעלות הנספחים (2 → 0):

`📄 SHSHAZ22-Karin.TXT · שורה 15434`

```cobol
HACHANOT-YAHID.
    ADD HACBAIT-201 TO EZ-NEHES059.   ADD HACBAIT-202 TO EZ-NEHES159.
    COMPUTE BHACHNEHES = EZ-NEHES059 + EZ-NEHES159.                  ← שכירות של צד הרשום
    ADD HACRIB-203 TO EZ-RIBIT267.  …
    COMPUTE BRIBIT = EZ-RIBIT167 + EZ-RIBIT267 + EZ-RIBIT367.         ← ריבית של צד הרשום
    ADD HACMAFT-210 TO BMAFT.   ADD HACDIV-211 TO BDIVIDEND.   …
    ADD SACH-REALI-RASHUM TO SACH-REALI-MESHUT.   …                   ← גם רווחי ההון
    PERFORM IPUS-RASHUM.
    PERFORM SIDUR-SIMUN-REVHON.
```

שדות ה־3xx (של בן/בת הזוג) לא נגעים. במסלול יחיד שנבחר כי `ITOTINCOME = 0` הם ממילא ריקים; בתושב חוץ (3, 8) — לא בהכרח, ואז `IHACHNEHES` ו־`IRIBIT` לא מחושבים כלל (הם מחושבים רק ב־`NX-HACHANOT-NIFRAD`).

**(ב) נפרד — `HACHANOT-NIFRAD`.** ארבעה מקרים, לפי השוואת היגיעה האישית:

`📄 SHSHAZ22-Karin.TXT · שורה 14802`

```cobol
IF (SIKUM-HACHISHI-RASHUM + SIKUM-HACHISHI-BENZUG) = 0               ← (1) לשניהם אין יגיעה אישית
    IF SIKUM-RECHUSH-RASHUM > 0  PERFORM HIBUR-RECHUSH-RASHUM  MOVE 1 TO COD-HIBUR
    ELSE                         PERFORM SIDUR-SIMUN-REVHON
    GO TO NX-HACHANOT-NIFRAD.
IF SIKUM-HACHISHI-RASHUM = SIKUM-HACHISHI-BENZUG   … אותו דבר, COD-HIBUR 2   ← (2) שווה
IF SIKUM-HACHISHI-RASHUM > SIKUM-HACHISHI-BENZUG   … אותו דבר, COD-HIBUR 3   ← (3) הרשום גבוה
IF SIKUM-HACHISHI-RASHUM < SIKUM-HACHISHI-BENZUG                             ← (4) בן/בת הזוג גבוה
    IF SIKUM-RECHUSH-MESHUT = 0
        PERFORM SHTILA-LMESHUTAF THRU EX-HIBUR-BENZUG
        PERFORM SIDUR-SIMUN-REVHON
        GO TO NX-HACHANOT-NIFRAD
    ELSE
    PERFORM HIBUR-RECHUSH-BENZUG THRU EX-HIBUR-BENZUG
    PERFORM HAFACHA-SIMUN-REVHON
    MOVE 4 TO COD-HIBUR.
```

| מקרה | הרכוש הרשום (2xx) | הרכוש המשותף (0xx/1xx) | הרכוש של בן/בת הזוג (3xx) | `COD-HIBUR` |
|---|---|---|---|---|
| 1–3 (הרשום ≥ בן/בת הזוג) | לצד הרשום | נשאר בצד הרשום | נשאר אצל בן/בת הזוג | 1 / 2 / 3 (אם לרשום יש רכוש; אחרת לא נקבע) |
| 4, אין משותף | לצד הרשום (`SHTILA`) | — | נשאר אצל בן/בת הזוג | לא נקבע |
| 4, יש משותף | לצד הרשום | **עובר לבן/בת הזוג** | נשאר + מקבל את המשותף | 4 |

כלומר: **הרכוש המשותף הולך לבן הזוג שהכנסתו מיגיעה אישית גבוהה יותר**, ובשוויון — לרשום. זה מתיישב עם כלל הייחוס הידוע בדיני המס לחישוב נפרד, אבל את ההתאמה לנוסח החוק לא בדקנו.

שימו לב שבמקרים 1–3, כשלרשום **אין** רכוש, `COD-HIBUR` לא נקבע ונשאר 0 — גם אם יש רכוש משותף.

**(ג) מאוחד — `HACHANOT-MEUHAD`.**

`📄 SHSHAZ22-Karin.TXT · שורה 14851`

```cobol
HACHANOT-MEUHAD.
    IF SIKUM-RECHUSH-BENZUG > 0                                       ← לבן/בת הזוג יש רכוש משלו
        ADD IMISHMAROT TO BMISHMAROT   ADD IHACHAVODA TO BHACHAVODA   … (9 צמדים)
        MOVE 0 TO IMISHMAROT IHACHAVODA … SIKUM-HACHISHI-BENZUG       ← היגיעה האישית של I עוברת ל־B
        COMPUTE SIKUM-HACHISHI-RASHUM = …
        MOVE 1 TO SW-NIFRAD
        GO TO EX-HACHANOT-MEUHAD
    ELSE
        PERFORM HIBUR-RECHUSH-RASHUM
        COMPUTE BHACHNEHES = …   COMPUTE BRIBIT = … .
```

- **בלי רכוש לבן/בת הזוג:** הרכוש הרשום עובר לצד הרשום, וזהו. היגיעה האישית של שניהם נשארת במקומה; מנוע המאוחד מטפל בהם.
- **עם רכוש לבן/בת הזוג:** כל ההכנסה **מיגיעה אישית** של בן/בת הזוג מצטרפת לרשום, `SW-NIFRAD = 1`, ו־[HEM-HACHANOT](835-hem-hachanot.md) משנה את סוג החישוב (2 → 1, 7 → 6) ומריצה **גם** את `HACHANOT-NIFRAD`. מכיוון שהיגיעה האישית של בן/בת הזוג הוא עכשיו 0, ההכנה הנפרדת תיפול למקרה (3): הרכוש של בן/בת הזוג נשאר אצלו. בפועל: יגיעה אישית — מאוחדת אצל הרשום; רכוש — נפרד. ההיגיון העסקי מאחורי זה לא אומת מול מקור.

**(ד) סיום — `NX-HACHANOT-NIFRAD`.** שכירות וריבית לכל צד, מהשדות אחרי הייחוס:

`📄 SHSHAZ22-Karin.TXT · שורה 14842`

```cobol
NX-HACHANOT-NIFRAD.
    COMPUTE BHACHNEHES = EZ-NEHES059 + EZ-NEHES159.
    COMPUTE BRIBIT     = EZ-RIBIT167 + EZ-RIBIT267 + EZ-RIBIT367.
    COMPUTE IHACHNEHES = HACBAIT-301 + HACBAIT-302.
    COMPUTE IRIBIT     = HACRIB-303 + HACRIB-304 + HACRIB-305.
```

## מה יישבר אם תשנו

- **כלל הייחוס הוא ההשוואה ב־(ב).** שינוי בה — למשל מי מנצח בשוויון — משנה מס בכל תיק נפרד עם רכוש משותף.
- **`HIBUR-RECHUSH-BENZUG THRU EX-HIBUR-BENZUG` מריץ גם את `SHTILA-LMESHUTAF`** (היא יושבת ביניהן). זה מכוון — ראו [837](837-hibur-rechush.md) — אבל הזזת אחת מהן שוברת את מקרה 4.
- **מאוחד שמשנה את עצמו לנפרד.** כל שינוי ב־`HACHANOT-MEUHAD` משפיע גם על המנוע שירוץ (`EZ-HISHUV` 2 → 1). בדקו את הניתוב ב־`EX-SIKUMHACH` ([חלק 5](25-separate-joint-engines.md)).
- **צמדי השדות** — כל מקור רכוש חדש חייב להיכנס לכל השגרות שמעבירות רכוש (ארבע שגרות, 43 צמדים בכל אחת) ול־`IPUS-RASHUM`. בדקנו שהרשימות היום זהות זו לזו.
- **`IHACHNEHES` / `IRIBIT` מחושבים רק בנפרד.** במסלול יחיד ובמאוחד בלי רכוש לבן/בת הזוג הם נשארים 0.

## קישורים

[חלק 3 §6](23-preparation.md#6-בחירת-מסלול-ההכנה) (הסיפור) · [HEM-HACHANOT](835-hem-hachanot.md) (בחירת המסלול) · [שגרות ההעברה](837-hibur-rechush.md) · [חלק 5](25-separate-joint-engines.md) (מנועי הנפרד והמאוחד) · [MISUI-HON](822-misui-hon.md) (מה קורה עם קודי הבעלות שמוספרו מחדש).

<!-- nav:start -->

---

**הקודם:** [HEM-HACHANOT — ריכוז הכנסות ובחירת מסלול ההכנה](835-hem-hachanot.md) · [תוכן העניינים](../README.md#תוכן-העניינים) · **הבא:** [HIBUR-RECHUSH / SHTILA / SIDUR-SIMUN — שגרות העברת הרכוש](837-hibur-rechush.md)

<!-- nav:end -->
