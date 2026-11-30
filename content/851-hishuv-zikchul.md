---
title: HISHUV-ZIKCHUL — זיכוי בגין מס ששולם בחו״ל
level: רמה 4 · משפחה · סיום
group: רמה 4 — פסקאות
order: 851
---

# `HISHUV-ZIKCHUL` — זיכוי בגין מס ששולם בחו״ל

> **📍 מיקום בקוד**
> `HISHUV-ZIKCHUL`: שורות **16843–17299**. שגרות העזר: `HISHUV-TIKRA-RAGIL` (17301), `HISHUV-CHUL-YESEF` (17321), `HISHUV-MAS-LCHUL` (17343, עם `HAFCHUL` / `NEXTCHUL` / `LASTCHUL` / `HAFCHULSF`), `TIKUN-ITROT-MEYUCHADIM` (17364), `TIKUN-ITROT-REGILIM` (17414), `HISHUV-TIKRA-BFOAL` (17518), `TIKUN-TELEM-HON-CHUL` (17526), `SACH-MAS-REVHON-TELEM` (17546), `TIKUN-TELEM-HON-CHUL-RAGIL` (17560), `SHMIRAT-ITROT-MEYUCHADIM` (17585), `SHMIRAT-ITROT-REGILIM` (17617).
> נקראת שלוש פעמים, רק כשיש שורות חו״ל (`IN-MIS-NIG-CHUL > 0`): ביחיד ובתושב חוץ (6956, `SW-B-I = 1`), בנפרד (9585, `SW-B-I = 2` — שני בני הזוג יחד), במאוחד (11536, `SW-B-I = 1`).

## התפקיד — מה היא עושה ולמה

מי שהכנסתו מחו״ל כבר שילם עליה מס שם, מקבל זיכוי — אבל **לא יותר מהמס הישראלי על אותה הכנסה**. השגרה עושה את זה לכל סוג של הכנסה מחו״ל בנפרד:

1. **התקרה** — כמה מס ישראלי מגיע לסוג הזה. שתי שיטות: חלק יחסי מהמס הרגיל (לרוב הסוגים), או שיעור קבוע × ההכנסה (לסוגים בשיעור מיוחד). לשתיהן מתווסף החלק היחסי של מס היסף.
2. **הזיכוי** — המס ששולם בחו״ל, עד התקרה. מה שמעל התקרה — **יתרה** (`ZIKMOV…`), שנרשמת ביומן להעברה לשנים הבאות.
3. **הסכום** — `ZIKCHUL`, עד גובה כל המס (`BMAS`, או `BMAS + IMAS` בנפרד).
4. **התאמות** — זיכוי מיוחד (קוד 188), והפחתת הזיכוי על רווחי הון מהמס של כל נספח.

`ZIKCHUL` מופחת מהמס בסוף המנוע: `SACHMAS = BMAS − ZIKCHUL` ([846](846-matan-knasot.md) (ז)).

## איפה זה יושב בתמונה הגדולה

```mermaid
graph TD
  A["846 · BMAS אחרי זיכויים · IN-MIS-NIG-CHUL > 0"] --> Z["HISHUV-ZIKCHUL"]
  M["HISHUV-MAS-LCHUL · לפני HAFHET · MAS-RAGIL"] -.-> Z
  Z --> T1["לכל סוג: תקרה · HISHUV-TIKRA-RAGIL או שיעור קבוע + HISHUV-CHUL-YESEF"]
  T1 --> T2["זיכוי = min(מס בחו״ל, תקרה) · יתרה → ZIKMOV…"]
  T2 --> S["ZIKCHUL · יומן 598 · עד BMAS"]
  S --> K188["קוד 188 · ZIK188 · יומן 588"]
  K188 --> IT["SHMIRAT-ITROT-… · יתרות ביומן 501–565"]
  IT --> H["TIKUN-TELEM-HON-CHUL · הפחתה מהמס לנספח"]
  H --> E["846 · SACHMAS = BMAS − ZIKCHUL"]
```

## מה נכנס ומה יוצא

- **נכנס:** שדות החו״ל מ־[TEINA-CHUL](814-teina-chul.md) — המס ששולם (`CHUL401`…`CHUL431`) וההכנסה (`CHUL442`…`CHUL470`); `MAS-RAGIL` (המס על ההכנסה הרגילה אחרי זיכויים, מ־`HISHUV-MAS-LCHUL`); `BTOTRAGIL`/`ITOTRAGIL`, `BYESEF`/`IYESEF`, `BTOTYESEF`/`ITOTYESEF`; `BMAS`, `IMAS`; `SADE188`; `SW-NEMANUT`; `SW-B-I`.
- **יוצא:** `ZIKCHUL`; `ZIK188`; יתרות `ZIKMOV401`…`ZIKMOV465`; `MAS-SOFI-TAV(I)` מוקטן; יומן: **598** (סך הזיכוי), **588** (קוד 188), **501–524, 565** (יתרות לפי סוג).

## הקוד, מוסבר

**(א) המס הרגיל אחרי זיכויים — `HISHUV-MAS-LCHUL`.** נקראת עוד לפני `HAFHET` (שורה 6810). היא מפחיתה את הזיכויים (`EZER-ZIK1`) מ־`MAS-RAGIL-CHUL(1…15)` — כמו `HAFHET`, אבל על עותק — וסוכמת את התוצאה ל־`MAS-RAGIL`. זה הבסיס לתקרה היחסית.

**(ב) תקרה יחסית — `HISHUV-TIKRA-RAGIL`.**

`📄 SHSHAZ22-Karin.TXT · שורה 17316`

```cobol
COMPUTE EZER ROUNDED = HACH-SAL / TOTRAGIL.            ← חלק ההכנסה מחו״ל מכל ההכנסה הרגילה
COMPUTE TIKRA-RAGIL ROUNDED = EZER * MAS-RAGIL.        ← אותו חלק מהמס הרגיל
```

`HISHUV-CHUL-YESEF` עושה אותו דבר למס היסף (`HACH-SAL / TOTYESEF × MYESEF`). כש־`SW-B-I = 2` — שני בני הזוג נסכמים.

**(ג) הסוגים.** כל בלוק בודק סוג אחד: אם `CHUL4xx` (מס ששולם) > 0, מחשב תקרה מההכנסה המתאימה, ומוסיף ל־`ZIKCHUL` את הקטן מביניהם:

| מס ששולם | הכנסה | תקרה |
|---|---|---|
| 401 | 450 | יחסית; **בנאמנות** — 47% (`MASMERAVI`) |
| 402, 403, 405, 406, 408 | 448, 458, 459, 467, 469 | יחסית |
| 404 / 407 / 423 | 445 + 468 | יחסית, ועוד `CHUL442` |
| 411 | 461 | 40% |
| 412 / 415 / 428 / 429 | 460 + … | 15% ועוד |
| 413 / 414 / 431 | 455 + 454 + 462 | 30% ועוד |
| 416 | 427 | 35% (`ZIKHIMUR`) |
| 418 | 465 | 30% (`MASDIV-CHAMIZ`) |
| 410 | 463 | `HEVMAS` (23%) |
| 424 | 470 | 30% |
| 420, 422 | רווחי הון | לפי `HACH-REALI-KOLEL` ו־`TIKHONCHUL` |

(שמות הסוגים — ב[נספח א׳](90-appendix-field-codes.md), במשפחת `Cnnn`. השיעורים כתובים בקוד.)

**(ד) הסיכום וההגבלה.**

`📄 SHSHAZ22-Karin.TXT · שורה 17243`

```cobol
MOVE 598 TO KHD (NIGHD).   MOVE ZIKCHUL TO SHD (NIGHD).
COMPUTE ZIKCHUL = ZIKCHUL - ZIKHIMUR - ZIKNEMANUT.        ← הימורים ונאמנות — בצד
IF SW-B-I = 1  MOVE BMAS TO MAS  ELSE  COMPUTE MAS = BMAS + IMAS.
IF ZIKCHUL > MAS   MOVE MAS TO ZIKCHUL ZIKCHUL-BFOAL       ← לא יותר מכל המס
    IF SW-CHUL-MUGBAL = 1   PERFORM TIKUN-ITROT-MEYUCHADIM …
…
COMPUTE ZIKCHUL = ZIKCHUL + ZIKHIMUR + ZIKNEMANUT.        ← מוחזרים בסוף
```

- **הזיכוי על הימורים ונאמנות לא נבדק מול המס הכולל** — הוא מוצא לפני ההגבלה ומוחזר אחריה. (המס עליהם נוסף ל־`BMAS` רק **אחרי** הקריאה, בשורות 6960/6965 — ולכן `MAS` עוד לא כולל אותו.) · רשום גם ב־[ממצאים](76-findings.md) (מ6).
- **כשהסכום חתוך,** `TIKUN-ITROT-MEYUCHADIM` / `-REGILIM` מחשבות מחדש את היתרות כך שיתאימו לזיכוי שניתן בפועל.
- **קוד 188** (`ZIK188`) — עד המס שנשאר אחרי `ZIKCHUL`, ועד המס הרגיל ועוד יסף פחות הזיכוי על ההכנסות הרגילות. יומן 588.

**(ה) רווחי הון.** כשיש מס רווחי הון (`MASHON`) וזיכוי עליו (`ZIKHON`, `ZIKHON-ERC`), `TIKUN-TELEM-HON-CHUL` מוריד את הזיכוי מהמס של הנספחים (`MAS-SOFI-TAV(I)`) לפי הסדר, מהראשון ועד שהזיכוי נגמר — רק נספחים עם `KOD-HUL-RH > 0` ובלי סוגים 53, 60, 61, 63, 64. במנועים, אחרי `SACHMAS`, `TIKUN-TELEM-HON-CHUL-RAGIL` עושה תיקון דומה כש־`SACHMAS` קטן מסך המס על הנספחים.

## מה יישבר אם תשנו

- **השיעורים הקבועים** (40%, 35%, 30%, 15%, 47%, `HEVMAS`) כתובים בתוך הבלוקים. הם צריכים להתאים לשיעורים שבהם ממוסה אותה הכנסה בישראל ([846](846-matan-knasot.md)) — אין קשר אוטומטי.
- **סוג הכנסה חדש מחו״ל** = handler חדש ב־[TEINA-CHUL](814-teina-chul.md), בלוק כאן, יתרה (`ZIKMOV…`) ושורה ב־`SHMIRAT-ITROT-MEYUCHADIM` / `SHMIRAT-ITROT-REGILIM` עם קוד יומן.
- **`MAS-RAGIL` מחושב לפני `HAFHET`** ב־`HISHUV-MAS-LCHUL`. אם תשנו את סדר הזיכויים ב־`HAFHET`, גם התקרה היחסית תשתנה.
- **ההגבלה מול `MAS` לא כוללת את המס הקבוע שנוסף אחר כך** (שכר דירה, הימורים, פנסיה…). אם תזיזו את הקריאה, ההגבלה תשתנה.
- **`SW-B-I`** קובע אם לסכם את שני בני הזוג. בנפרד = 2, ולכן התקרות והמגבלה הן לזוג יחד.

## קישורים

[TEINA-CHUL](814-teina-chul.md) (טעינת שדות החו״ל) · [846](846-matan-knasot.md) (איפה נקראת, ו־`SACHMAS`) · [847](847-hishnif-shahar.md) · [848](848-hishmesh-shahar.md) · [HUZHISH](850-huzhish.md) · [EX-SIKUMHACH](840-ex-sikumhach.md) (נאמנות) · [נספח ב׳](91-appendix-output-codes.md) · *[מדריך שינוי](73-change-guide.md)*.

<!-- nav:start -->

---

**הקודם:** [HUZHISH — מנוע תושב החוץ](850-huzhish.md) · [תוכן העניינים](../README.md#תוכן-העניינים) · **הבא:** [HACOL — בסיס המקדמות והכנת הפלט](852-hacol.md)

<!-- nav:end -->
