---
title: EZ-RIKUZHON — הפעלת ההכנות וסכומי ההכנסה
level: רמה 4 · פסקה · הכנות
group: רמה 4 — פסקאות
order: 832
---

# `EZ-RIKUZHON` — הפעלת ההכנות וסכומי ההכנסה הכוללת

> **📍 מיקום בקוד**
> שורות **4557–4691** · 135 שורות · אין אליה `PERFORM` — נכנסים **בנפילה** מ־[RIKUZREVAHON](830-sikumhach-shahar.md). בסופה נופלים ל־`EX-SIKUMHACH` (שורה 4692), שמנתבת את התיק למנוע החישוב (ראו [חלק 5](25-separate-joint-engines.md)).
> קוראת ל־`HACHANOT-HISHUV` (שורות 14043–14800 — [ניכוי אובדן כושר](833-hish-ovdan-kosher.md), [קרן השתלמות](834-hish-kerenh.md) ו־`HEM-HACHANOT`), ול־`HISHUV-PTORIM` (פטורים על ריבית).

## התפקיד — מה היא עושה ולמה

זו הפסקה האחרונה לפני מנועי החישוב, והיא סוגרת את שלב ההכנות:

1. **מריצה את ההכנות** — `PERFORM HACHANOT-HISHUV`: שני הניכויים שמפחיתים הכנסה, ואחריהם ריכוז ההכנסות לפי יגיעה אישית ורכוש ובחירת מסלול החישוב.
2. **מחשבת את ההכנסה הכוללת** של כל בן זוג — `BTOTINCOME` ו־`ITOTINCOME`.
3. **מטפלת בהכנסות ריבית** שיש עליהן פטורים (קודים 076, 078, 126, 142 ותאומיהם) — מריצה את [HISHUV-PTORIM](838-hishuv-ptorim.md) ומורידה מהסכומים את החלק שפטור.
4. **מעדכנת את ההכנסה מעבודה** (`BWORKINC`/`IWORKINC`) ומגבילה לפיה את `BSHLITA`/`ISHLITA`.

## איפה זה יושב בתמונה הגדולה

```mermaid
graph TD
  RZ["RIKUZREVAHON · נפילה"] --> EZ["EZ-RIKUZHON"]
  EZ --> HH["HACHANOT-HISHUV · אובדן כושר · קרן השתלמות · HEM-HACHANOT"]
  HH --> TOT["BTOTINCOME / ITOTINCOME"]
  TOT --> LOG["שורות יומן 888 / 988"]
  LOG --> R{"יש ריבית עם פטור · וקוד 243 ≠ 3?"}
  R -->|"כן"| PT["HISHUV-PTORIM · הוספת הריבית החייבת · שורת יומן 860"]
  R -->|"לא"| W
  PT --> W["BWORKINC · תקרת BSHLITA"]
  W --> EX["EX-SIKUMHACH · ניתוב למנוע"]
```

## מה נכנס ומה יוצא

- **נכנס:** כל שדות ההכנסה שנטענו ([Rnnn](813-rnnn-handlers.md)), אחרי שההכנות הפחיתו אותם; צוברי רווח ההון מ־[SIKUM-REVAHON](831-sikum-revahon.md); `SIKUM-HACHISHI-…` / `SIKUM-RECHUSH-BENZUG` מ־`HEM-HACHANOT`; `EZ-HISHUV` (סוג החישוב שנקבע בהכנות); קוד 243 (`SADE-243`).
- **יוצא:** `HISHUV`; `SW-NIFRAD = 0`; `BTOTINCOME`, `ITOTINCOME` (ועותקי `-1`); `BTOTRAGIL…` / `ITOTRAGIL…`; `BWORKINC`, `IWORKINC`; `BSHLITA`/`ISHLITA` מוגבלים; ושורות יומן 888, 988, 860.

## הקוד, מוסבר

**(א) קודם ההכנות.**

`📄 SHSHAZ22-Karin.TXT · שורה 4557`

```cobol
EZ-RIKUZHON.
    PERFORM HACHANOT-HISHUV THRU EX-HACHANOT-HISHUV.     ← 14043–14800: OVDAN-KOSHER · KERENH · HEM-HACHANOT
    MOVE EZ-HISHUV TO HISHUV.                            ← סוג החישוב כפי שנקבע בהכנות
    MOVE 0 TO SW-NIFRAD.
```

`HACHANOT-HISHUV` עצמה היא תווית בלבד (שורה 14043); ה־`PERFORM … THRU EX-HACHANOT-HISHUV` מריץ **בנפילה** את כל מה שבין 14043 ל־14800: `HISH-OVDAN-KOSHER`, `HISH-KERENH`, `HEM-HACHANOT` ו־`NEXT-HACHANOT-HISHUV`. לכן כל הסכומים בהמשך הפסקה הם **אחרי** הניכויים.

**(ב) ההכנסה הכוללת — לא סימטרית.**

`📄 SHSHAZ22-Karin.TXT · שורה 4574`

```cobol
COMPUTE BTOTINCOME = BHACHAVODA + BMISHMAROT + BHACHMEHKAR + BHACHKAVIL
        + BHACHLOKAVIL + BHACHLONIHEL + BHACHNEHES + BHACHLONIHELB + BRIBIT + BMAFT
        + BHACHMUGBAL + BPATENT + BDIVIDEND + … + MILUIM-115 + BHACH35-050
        + SACH-REALI-MESHUT + SACH-25-REALI-MESHUT + … + SACH-SHINUY-REALI-MESHUT
        + HACHNEMANUT.                                                  ← כ־50 רכיבים
COMPUTE ITOTINCOME = IHACHAVODA + IMISHMAROT + IHACHMEHKAR + IHACHKAVIL
        + IHACHLONIHELB + IHACHLOKAVIL + IHACHLONIHEL
        + IHACHAKLAY-169 + SIKUM-RECHUSH-BENZUG.                        ← 9 רכיבים
```

- אצל בן/בת הזוג, כל ההכנסה מרכוש כבר סוכמה מראש ל־`SIKUM-RECHUSH-BENZUG` (ב־`HEM-HACHANOT`), ולכן הרשימה קצרה. אצל הרשום הרכיבים כתובים אחד־אחד.
- **רווחי הון בבעלות משותפת (`…-MESHUT`) נספרים בהכנסה של הרשום.** בהמשך, שגרות ה־`HIBUR` מחלקות אותם לפי מסלול החישוב ([חלק 3](23-preparation.md)).

**(ג) "הכנסה רגילה" — שלושה סכומים.** לכל בן זוג: `BTOTRAGIL`, `BTOTRAGIL-HON` ו־`BTOTRAGILY` (ובאותו אופן `I…`). שניים מהם **מחזירים** את הניכויים שהופחתו (`BHOZ-KERENH`, `BKOSHER-HAF`) — כלומר הם ההכנסה **לפני** אובדן כושר וקרן השתלמות. בפועל:

- `BTOTRAGIL` (ו־`ITOTRAGIL`) נקראים בהמשך ב־`HISHUV-TIKRA-RAGIL` (שורה 17301) וב־`HAFHETSF-3`.
- `BTOTRAGIL-HON` משמש **רק** כדי לרשום ביומן את קוד **888** (או **988** לבן/בת הזוג), וגם זה רק כשיש הכנסה מוגבלת (`BHACHMUGBAL` / `HACMUG35-313`).
- `BTOTRAGILY` משמש בהמשך ב־`HACOL`, `MATAN-KNASOT` ו־`SANK1-2`.
- `BTOTINCOME-1` לא נקרא בתוכנית, אבל הוא חלק מרשומת השומה `RESHUMA` שחוזרת למערכת הקוראת.

**(ד) ריבית עם פטור.**

`📄 SHSHAZ22-Karin.TXT · שורה 4645`

```cobol
IF SADE-243 NOT = 3
   IF BHACHRIB10-076 > 0 OR BHACHRIB15-078 > 0 OR IHACHRIB10-316 > 0 OR IHACHRIB15-317 > 0
      OR BHACHRIB20-126 > 0 OR IHACHRIB20-326 > 0 OR BHACHRIB25-142 > 0 OR IHACHRIB25-342 > 0
      PERFORM HISHUV-PTORIM THRU EX-HISHUV-PTORIM
      COMPUTE PTOR-BEFOAL = (PTOR-MEUT + PTOR-GIL + PTOR-KIZVA) - SACH-PTORIM
      IF PTOR-BEFOAL > 0   … MOVE 860 TO KHD (NIGHD) …                  ← יומן: הפטור שניתן בפועל
      COMPUTE BTOTINCOME = BTOTINCOME + BHACHRIB15-078 + … - SHMOR-078 - SHMOR-076 - …
      COMPUTE ITOTINCOME = ITOTINCOME + IHACHRIB15-317 + … - SHMOR-317 - SHMOR-316 - …
      COMPUTE SIKUM-RECHUSH-BENZUG = SIKUM-RECHUSH-BENZUG + …   (אותם רכיבים)
```

- הכנסות הריבית האלה **כבר נכללו** ב־`BTOTINCOME` שבסעיף (ב) (ובצד בן/בת הזוג — דרך `SIKUM-RECHUSH-BENZUG`). `HISHUV-PTORIM` שומרת את ערכן המקורי ב־`SHMOR-…` ומקטינה אותן בסכום הפטור (מעוטי יכולת, גיל, קצבה — ראו [838](838-hishuv-ptorim.md)). השורות כאן מוסיפות את הריבית **אחרי** ומחסירות את **לפני** — כלומר מורידות מההכנסה בדיוק את הפטור שנוצל. אם קוד 243 שווה 3, או שאין ריבית כזו — אין פטור, והריבית נשארת בהכנסה במלואה.
- התנאי `SADE-243 NOT = 3` משווה את **הערך** של קוד 243 (לפי [נספח א׳](90-appendix-field-codes.md): "ריבית מפקדונות") למספר 3. המשמעות של הערך 3 לא אותרה.
- `HISHUV-PTORIM` ושגרות העזר שלה: [838](838-hishuv-ptorim.md).

**(ה) הכנסה מעבודה ותקרת `BSHLITA`.**

`📄 SHSHAZ22-Karin.TXT · שורה 4563`

```cobol
MOVE SADE158 TO BWORKINC.   ADD BMISHMAROT TO BWORKINC.   ADD BHACHMEHKAR TO BWORKINC.
…
COMPUTE BWORKINC = BWORKINC - SADE158 + BHACHAVODA.        ← (שורה 4686) מחליפים את הקוד הגולמי בסכום המעובד
IF BSHLITA > BWORKINC  MOVE BWORKINC TO BSHLITA.
```

`BWORKINC` מתחיל עם הערך של קוד 158, ובסוף הפסקה מחליף אותו ב־`BHACHAVODA` (שכר אחרי הניכויים, כולל מענקים). אף אחד לא קורא את `BWORKINC` בין שתי השורות — הצעד הראשון הוא שריד. בפועל `BWORKINC = BHACHAVODA + BMISHMAROT + BHACHMEHKAR`, ו־`BSHLITA` (שנצבר מקודים 018, 258, 358) מוגבל לסכום הזה.

## מה יישבר אם תשנו

- **מקור הכנסה חדש לרשום** צריך להיכנס ל־`BTOTINCOME` כאן במפורש. מקור חדש לבן/בת הזוג צריך להיכנס ל־`SIKUM-RECHUSH-BENZUG` (או ל־`ITOTINCOME` ישירות). את ההבדל קל לפספס.
- **פטורי הריבית** מופחתים מההכנסה **רק** דרך סעיף (ד). שינוי התנאי (רשימת הקודים, או `SADE-243`) מבטל את כל הפטורים.
- **`HACHANOT-HISHUV` רצה ראשונה ומשנה שדות במקום.** אל תעבירו חישוב שמסתמך על הסכומים **לפני** הניכויים אל אחרי ה־`PERFORM`, ולהפך.
- **`EZ-HISHUV`** משמש גם כשדה עזר בהחלפת הגיל ב־[SOF-TEINA](815-sof-teina.md), ורק כאן הוא כבר מחזיק את סוג החישוב (שנקבע ב־`HEM-HACHANOT`). שימוש נוסף בו באמצע ההכנות ישבש את הניתוב.
- **הנפילה ל־`EX-SIKUMHACH`** — הוספת קוד אחרי שורה 4691 תרוץ לפני הניתוב לכל המנועים.

## קישורים

[חלק 3](23-preparation.md) (הסיפור) · [SIKUMHACH-SHAHAR](830-sikumhach-shahar.md) · [SIKUM-REVAHON](831-sikum-revahon.md) · [אובדן כושר עבודה](833-hish-ovdan-kosher.md) · [קרן השתלמות](834-hish-kerenh.md) · [חלק 5](25-separate-joint-engines.md) (הניתוב `EX-SIKUMHACH`) · *[אינדקס שדות](72-field-index.md)* (`BTOTINCOME`).

<!-- nav:start -->

---

**הקודם:** [SIKUM-REVAHON — ריכוז רווחי ההון לפי בן זוג ושיעור](831-sikum-revahon.md) · [תוכן העניינים](../README.md#תוכן-העניינים) · **הבא:** [HISH-OVDAN-KOSHER — ניכוי ביטוח אובדן כושר עבודה](833-hish-ovdan-kosher.md)

<!-- nav:end -->
