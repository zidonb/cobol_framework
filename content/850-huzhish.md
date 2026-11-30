---
title: HUZHISH — מנוע תושב החוץ
level: רמה 4 · פסקה · סיום
group: רמה 4 — פסקאות
order: 850
---

# `HUZHISH` — מנוע תושב החוץ (והנאמנות)

> **📍 מיקום בקוד**
> `HUZHISH`: שורות **11614–12068**. ניכויים עד `NIKHUZSF` (11671); שכבות ומס ב־`HUZHISH-SHAHAR-HEM` (11682–11886); זיכויים מ־`ZIKUIHUZ` (11888) עד `ZIKUIHUZSF` (12067).
> השורה האחרונה: `GO TO NEXT-HISHHUZ` (12068) — **קפיצה חזרה לתוך מנוע היחיד** (שורה 5703).
> מגיעים מ־[EX-SIKUMHACH](840-ex-sikumhach.md): סוג 3 או 8 (תושב חוץ), או סוג 1/3 עם `NEMANUT = 5020` (נאמנות, `SW-NEMANUT = 1`).

## התפקיד — מה היא עושה ולמה

תושב חוץ מחושב כמו יחיד — רק על ההכנסה של הרשום, בלי בן/בת זוג ובלי השוואה. לכן `HUZHISH` היא עוד עותק של מנוע היחיד, אבל **חלקי**: היא מחליפה רק את החצי הראשון.

| חלק | מנוע היחיד | תושב חוץ |
|---|---|---|
| ניכויים | [841](841-hishyahid-shahar.md) | עותק, 11614–11681 |
| שכבות, `MASROUT`, `MISUI-HON` | [842](842-bef-b-sha.md) | עותק, 11682–11886 |
| זיכויים | [844](844-zik-family.md) | **רשימה אחרת**, 11888–12067 |
| יומן השכבות, הנחה, גיל 60 | [843](843-masrout.md) (ו), [845](845-hishuv-hanacha.md) | **אותו קוד** — `GO TO NEXT-HISHHUZ` |
| קנס, יסף, `HAFHET`, סיכום, זיכוי מס זר | [846](846-matan-knasot.md) | **אותו קוד** |

כלומר תושב החוץ מקבל גם את ההנחה על הכנסה מעבודה (המדרגות 10/14/20), את הנחת גיל 60, את מס היסף — כל מה שבחצי השני של מנוע היחיד.

## איפה זה יושב בתמונה הגדולה

```mermaid
graph TD
  R1["EX-SIKUMHACH · 3 / 8"] --> H["HUZHISH · GEMYAHID · ניכויים"]
  R2["EX-SIKUMHACH · נאמנות · SW-NEMANUT = 1"] --> H
  H --> L["HUZHISH-SHAHAR-HEM · שכבות · MASROUT · MISUI-HON"]
  L --> Z["ZIKUIHUZ · זיכויים של תושב חוץ"]
  Z -->|"GO TO NEXT-HISHHUZ"| N["מנוע היחיד משורה 5703 · יומן 600+"]
  N --> HN["הנחה · גיל 60 · 845"]
  HN --> K["קנס · יסף · HAFHET · BMAS · זיכוי מס זר · 846"]
  K --> HAC["HACOL · 852"]
```

## מה נכנס ומה יוצא

- **נכנס:** שדות הרשום (`B…`); קוד 138 (`KOD-138`, `HOD-138` — עובד זר חוקי), קוד 148 (`SADE148` — תושב אזור); `SW-NEMANUT`; `HACHNEMANUT`.
- **יוצא:** אותן תוצאות כמו מנוע היחיד — `BMAS`, `SACHMAS`, `MHBAS`, יומן 600+. `HISHUV` לא משתנה לתיק 3 / 8; בתיק נאמנות מסוג 1 הוא הופך ל־5 (כמו יחיד, שורה 6999).

## הקוד, מוסבר

**(א) ניכויים — כמעט כמו ביחיד.** אותם מקטעים ([841](841-hishyahid-shahar.md)), עם הבדלים ברשימת ההכנסות בשיעור קבוע:

- ב־`BTOTINNIK` (11636) אין `CHUL443`, ויש `HACH229`.
- ברצפה (11675) יש `HACHNEMANUT` ואין `CHUL443`.
- בהוצאה מהשכבות (11686–11696) מוציאים גם את `HACHNEMANUT` ולא את `CHUL443`.

**(ב) שכבות — בלי סינון בעלות.** כמו ב־[842](842-bef-b-sha.md): 14 בלוקים לפי מספר הנספח, ו־`SW-NIFRAD = 1` ל־`MISUI-HON`. בתיק נאמנות, `MISUI-HON` ממסה את הרווח הריאלי ב־47% (`MASMERAVI`) במקום השכבות ([840](840-ex-sikumhach.md)).

**(ג) הזיכויים של תושב חוץ — `ZIKUIHUZ`.**

`📄 SHSHAZ22-Karin.TXT · שורה 11918`

```cobol
ZIKTOSHEZOR-3.                                        ← קוד 148: תושב אזור
    IF SADE148 = 1   COMPUTE ZIKTOSHEZOR ROUNDED = NEKUDA * NEKBTOSHEZOR.     ← 27 = 2.25 נקודות
    IF SADE148 = 2
       IF (SW-BGIL-PRISHA = 1) OR (SW-IGIL-PRISHA = 1) OR (SW-109 > 0) OR (SW-309 > 0)
            COMPUTE ZIKTOSHEZOR ROUNDED = NEKUDA * NEKITOSHEZOR               ← 39 = 3.25 נקודות
       ELSE COMPUTE ZIKTOSHEZOR ROUNDED = NEKUDA * NEKBTOSHEZOR.
ZIKTOSHAVHUZ-3.                                       ← קוד 138: עובד זר חוקי
    IF (HOD-138 > 0) AND (KOD-138 = 9)   COMPUTE ZIKTOSHAVHUZ = NEKUDA * HOD-138 * 2.25
    IF (HOD-138 > 0) AND (KOD-138 = 7)   COMPUTE ZIKTOSHAVHUZ = NEKUDA * 12
    …  מוגבל לחלק של ההכנסה מעבודה במס (כמו ב־846 (ד))
```

| שגרה | מה | הערה |
|---|---|---|
| `ZIKOVEDET-NES3` | חצי נקודה לאישה | עם קוד 138 מסוג 7/9 — לפי חודשים (`HOD-138`) |
| `ZIKTOSHEZOR-3` | תושב אזור (קוד 148) | 2.25 נקודות, או 3.25 בגיל פרישה / נכות 100% |
| `ZIKTOSHAVHUZ-3` | עובד זר חוקי (קוד 138) | 2.25 נקודות, יחסית לחודשי העבודה (קוד 9), או נקודה אחת (קוד 7); מוגבל למס על ההכנסה מעבודה |
| `BZIKMISHMAROT-3`, `HISH-ZIKB-3`, `ZIKCX-3`, `ZIKCRET-3`, `ZIKTRUM143-3` | משמרות, גמל, תרומות, זיכוי מיוחד, הנצחה | עותקים של [844](844-zik-family.md) |

**אין כאן:** זיכוי תושב (`ZIKTOSHAV`), ילדים, עולה, תושב חוזר, יישוב, חייל, תואר, ריפוי (`BRIPUY` מאופס בשורה 11889).

**(ד) הקפיצה חזרה.** `ZIKUIHUZSF. GO TO NEXT-HISHHUZ.` מכאן רץ קוד מנוע היחיד, כולל `MATAN-KNASOT` ו־`GO TO HACOL`. שם יש גם הגבלה של `BYELED`, `BZIKPAOT`, `BHAYAL`, `BZIKSFAR` ([846](846-matan-knasot.md) (ד)); בתושב חוץ הם לא חושבו, ולכן הם אפס.

## מה יישבר אם תשנו

- **שינוי בחצי השני של מנוע היחיד (5703–7000) משפיע גם על תושבי חוץ ונאמנויות.** למשל, תנאי חדש שמניח שזיכוי התושב חושב, או קוד שמניח ש־`HISHUV` הוא 1/6/9.
- **אין `GO TO` חזרה אחר.** אם מישהו יעביר את `NEXT-HISHHUZ` או יוסיף קוד לפניה, גם `HUZHISH` תושפע.
- **רשימות ההכנסות בשיעור קבוע שונות** מאלה של מנוע היחיד (`CHUL443`, `HACHNEMANUT`). הוספת סוג הכנסה צריכה לעבור גם כאן.
- **`NEKBTOSHEZOR` / `NEKITOSHEZOR`** (27 / 39, בחודשים) — ערכים שנתיים ב־`TABNIK22`.

## קישורים

[EX-SIKUMHACH](840-ex-sikumhach.md) (הניתוב, הנאמנות) · [מנוע היחיד: 841](841-hishyahid-shahar.md) · [842](842-bef-b-sha.md) · [844](844-zik-family.md) · [845](845-hishuv-hanacha.md) · [846](846-matan-knasot.md) · [זיכוי מס זר](851-hishuv-zikchul.md) · [HACOL](852-hacol.md) · [חלק 6 §1](26-foreign-finalisation.md#1-מנוע-תושב-החוץ--huzhish) · [נספח א׳](90-appendix-field-codes.md) (138, 148) · *[מדריך שינוי](73-change-guide.md)*.

<!-- nav:start -->

---

**הקודם:** [ההשוואה נפרד / מאוחד — איזו שומה נשמרת](849-hashvaa.md) · [תוכן העניינים](../README.md#תוכן-העניינים) · **הבא:** [HISHUV-ZIKCHUL — זיכוי בגין מס ששולם בחו״ל](851-hishuv-zikchul.md)

<!-- nav:end -->
