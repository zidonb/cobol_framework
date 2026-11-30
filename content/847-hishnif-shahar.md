---
title: HISHNIF-SHAHAR — המנוע הנפרד (שני מעברים)
level: רמה 4 · פסקה · מנועים
group: רמה 4 — פסקאות
order: 847
---

# `HISHNIF-SHAHAR` — המנוע הנפרד: שני מעברים של מנוע היחיד

> **📍 מיקום בקוד**
> `HISHNIF-SHAHAR`: שורות **7006–9659**. מעבר בן/בת הזוג: `NIKWIFE-SHA` (7012) … `SIKBAS-SHA-2` (8278). מעבר הרשום: `HISHNIF-BAAL` (8313) … `SIKBAS-SHASF-1` (9507). סיום: שורות 9509–9654, ו־`GO TO HISHMESH-SHAHAR`.
> מגיעים ב־`GO TO` מ־[EX-SIKUMHACH](840-ex-sikumhach.md), כשסוג החישוב 1, 6 או 9 ולבן/בת הזוג יש הכנסה (`FWIFE`) או הכנסה שמועברת לקיבוץ (`SW-IKIBUZ`).

## התפקיד — מה היא עושה ולמה

בחישוב נפרד, כל אחד מבני הזוג משלם מס על ההכנסה שלו. לכן המנוע הנפרד הוא בפועל **מנוע היחיד ([841](841-hishyahid-shahar.md)–[846](846-matan-knasot.md)) פעמיים**:

1. **מעבר בן/בת הזוג** — על שדות ה־`I…`, עם `SW-NIFRAD = 2`. התוצאה: `IMAS`.
2. **מעבר הרשום** — על שדות ה־`B…`, עם `SW-NIFRAD = 1`. התוצאה: `BMAS`.
3. **סיכום:** `SACHMAS = BMAS + IMAS − ZIKCHUL`. התוצאה נשמרת בצד, והתוכנית **תמיד** ממשיכה למנוע המאוחד ([848](848-hishmesh-shahar.md)), שמחשב חלופה. ההשוואה ביניהן — ב־[849](849-hashvaa.md).

הקוד של כל מעבר הוא **עותק** של מנוע היחיד, עם שמות שונים (`ZIKCX-1`, `HAFHET-2` …). הדף הזה מתאר רק את **ההבדלים**.

## איפה זה יושב בתמונה הגדולה

```mermaid
graph TD
  R["EX-SIKUMHACH · 1/6/9 + FWIFE או קיבוץ"] --> S0["HISHNIF-SHAHAR · RESHUMA → SAVING-LIFHISHNIF"]
  S0 --> W["מעבר בן/בת הזוג · שדות I · SW-NIFRAD = 2 · יומן 700+"]
  W --> WM["IMAS"]
  WM --> B["HISHNIF-BAAL · מעבר הרשום · שדות B · SW-NIFRAD = 1 · יומן 600+"]
  B --> BM["BMAS"]
  BM --> T["SACHMAS = BMAS + IMAS − ZIKCHUL"]
  T --> SV["RESHUMA → SAVING-HISHNIF · SAVING-MASNIF = BMAS + IMAS"]
  SV --> RS["SAVING-LIFHISHNIF → RESHUMA · איפוס שדות פנסיה"]
  RS --> M["GO TO HISHMESH-SHAHAR · 848"]
```

## מה נכנס ומה יוצא

- **נכנס:** כל שדות ההכנסה, הניכויים והזיכויים של שני בני הזוג, אחרי [הכנת המסלול הנפרד](836-hachanot-maslulim.md) (שקבעה מי מקבל את הרכוש המשותף).
- **יוצא:** `IMAS`, `BMAS`, `SACHMAS`, `MHBAS` (סכום של שני המעברים); `SAVING-HISHNIF` (עותק של כל `RESHUMA` אחרי החישוב הנפרד — כולל היומן); `SAVING-MASNIF` = `BMAS + IMAS`; `SAVING-MASOFI-RH(I)` (המס לכל נספח); `FMESH-AFTER-NIF` = 1.

**מפת העותקים** (העמודה הראשונה מקשרת לתיעוד המלא):

| מנוע היחיד | מעבר בן/בת הזוג | מעבר הרשום |
|---|---|---|
| [ניכויים](841-hishyahid-shahar.md) `GIVELEUMIB` … `NIKYAHID-SHAHARSF` | `NIKWIFE-SHA`, `GIVELEUMIW` … `NIKWIFE-SHASF` (7012–7088) | `GIVELEUMIB-1` … `NIKYAHID-SHAHARSF-1` (8327–8382) |
| [שכבות](842-bef-b-sha.md) `BEF-B-SHA`, `BEFMAS-SHA-BSF` | `BEF-W-SHA`, `BEFMAS-SHA-WSF` (7091–7160) | `BEF-B-SHA-1`, `BEFMAS-SHA-BSF-1` (8385–8484) |
| [זיכויים](844-zik-family.md) `ZIKALMAN` … `ZIKTRUM143` | `ZIKTOSHAVI` … `ZIKTRUM144` (7164–7861) | `ZIKGARUSHI-1` … `ZIKTRUM143-1` (8485–9133) |
| [הנחה](845-hishuv-hanacha.md) `BEFMAS-SHA-B`, `BEFHEMSHECH` | `BEFMAS-SHA-W`, `BEFHEMSHECHW` (7873–7924) | `BEFMAS-SHA-B-1`, `BEFHEMSHECH-1` (9134–9190) |
| [קנסות וסיום](846-matan-knasot.md) `MATAN-KNASOT` … `SIKBAS-SHA` | `MATAN-KNASOT-I` … `SIKBAS-SHA-2` (7926–8303) | עד `HAFHET-1`, `SIKBAS-SHA-1` (…–9511) |

שגרות **משותפות** (לא עותקים): [MASROUT](843-masrout.md), [MISUI-HON](822-misui-hon.md), `HISHUV-HANACHA`, `HAN-GIL60`, `BHORADAT-NIK` / `IHORADAT-NIK`.

## הקוד, מוסבר

**(א) שמירה בהתחלה.** `MOVE RESHUMA TO SAVING-LIFHISHNIF` (שורה 7007). `RESHUMA` (שורה 2322) היא רשומת השומה ב־`DFHCOMMAREA` — והיא מכילה **הרבה יותר מהפלט**: את תוצאות המס (`HISHUV`, `BMAS`, `IMAS`, `SACHMAS`, `MHBAS`), את רוב שדות ההכנסה והניכוי (`BLEUMI`, `NIKOIL116`, `ITOSHAV` …), ואת היומן (`NIGHD`, `KHD`, `SHD`). השמירה מאפשרת להחזיר את כל אלה לנקודת ההתחלה לפני החישוב המאוחד.

**(ב) מעבר בן/בת הזוג — מה שונה.**

- **צובר הניכויים** הוא `NIKWIFMON` (לא `NIKMAV`); ניכוי הגמל ב־`GEMNIFW`; ביטוח לאומי מקוד 189 (`EZ-ILEUMI189`) במקום 130.
- **ההכנסות בשיעור קבוע של בן/בת הזוג** הן קבוצה אחרת: `HACMUG35-313`, `HACHDIRA344`, `HACHDIRA345`, `HACHHIMUR346`, `ENRGIA347`, `HACHPENSIA338`, `MILUIM-360`. אין כאן מקבילה ל־`HACHMEUH123`, `HACHKABLAN128`, `HACH229` או `CHUL443` — אלה נמצאות רק אצל הרשום.
- **השכבות נבנות רק מהנספחים של בן/בת הזוג**, ו**נדחסות**:

`📄 SHSHAZ22-Karin.TXT · שורה 7108`

```cobol
MOVE 15 TO I-TAB.
PERFORM VARYING I FROM 1 BY 1 UNTIL I > BNISPACHIM
    IF SIMUN-RH-TAV (I) = 3                              ← רק נספחים של בן/בת הזוג
        MOVE SOGYHAC (I-TAB) TO KNISA-MAS-K
        … KNISA-MAS = KNISA-MAS-K - REVAH-REALI-TAV (I)   (או החלק שלא נפרס, או כלום אם KOD-24)
        SUBTRACT 1 FROM I-TAB
        MOVE KNISA-MAS TO SOGYHAC (I-TAB)
END-PERFORM.
COMPUTE J = I-TAB - 1.
PERFORM VARYING I FROM J BY -1 UNTIL I < 1
    MOVE SOGYHAC (I-TAB) TO SOGYHAC (I).                 ← השורות שנשארו = ההכנסה הרגילה
```

הנספח הראשון של בן/בת הזוג נכנס לשורה 15, השני ל־14, וכן הלאה. `MISUI-HON` מדלגת על נספחים של הרשום **בלי** להוריד את `J`, ולכן היא מגיעה לאותן שורות בדיוק. מעבר הרשום עושה אותו דבר עם `SIMUN-RH-TAV = 0` (שורה 8421). **מנוע היחיד לא מסנן כך** — ראו [842](842-bef-b-sha.md).

- **זיכויים שיש רק לבן/בת הזוג:** `ZIKIISHA` — חצי נקודה (`NEKLOOVED` = 6) כשלרשום אין הכנסה ואחד מבני הזוג בגיל פרישה או נכה 100% (קודים 109/309); `ZIKHAYELET` — חיילת משוחררת (קוד 324); `ZIKUIW` — `IZIKSP`, יומן 982. מספרי היומן של בן/בת הזוג שונים: 996 (תושב חוזר), 997, 937 (עודף תרומות).
- **`ZIKYSHVI` לא פעילה**, כמו `ZIKYSHV` במנוע היחיד: הקלט `EZ-ISFAR193` לא נטען (`R193` בהערה, שורה 3353).
- **הנחה וגיל 60** — אותה `HISHUV-HANACHA` על ההכנסה מעבודה של בן/בת הזוג; `HAN-GIL60` עם `SW-GIL60-BI = 2` ו־`YEARI > 59`. בקיבוץ (`SW-IKIBUZ`) — אין הנחה.
- **יומן:** `SW-TAB` = 700, `SW-TAB-NEW` = 730 (שורה 7864). כל הקודים המחושבים של בן/בת הזוג הם 700 + n ([נספח ב׳](91-appendix-output-codes.md)).
- **המס הקבוע שאחרי הזיכויים:** 344 (10%), 345 (15%), 346 (35%), 347 (31%), 338 (20%), 360 (25%) → `IMAS` (שורות 8257–8262).

**(ג) מעבר הרשום — כמעט מנוע היחיד.** ההבדלים: השכבות מסוננות (`SIMUN-RH-TAV = 0`); `MHBAS` **מתווסף** (`ADD … TO MHBAS`) לזה של בן/בת הזוג; מס מוסד כספי על `BREV-KASPI + IREV-KASPI` יחד; זיכוי מס זר `HISHUV-ZIKCHUL` עם `SW-B-I = 2`.

**(ד) סיכום ושמירה.**

`📄 SHSHAZ22-Karin.TXT · שורה 9609`

```cobol
IF MHS-KIZUZ-MHS > 0 OR SW-IKIZUZ-MHS = 1   …  (BMAS-AFTER-MHS …)     ← לא פעיל — ראו למטה
ELSE  COMPUTE SACHMAS = BMAS + IMAS - ZIKCHUL.
…
MOVE RESHUMA TO SAVING-HISHNIF.
COMPUTE SAVING-MASNIF = BMAS + IMAS.
PERFORM … MOVE MAS-SOFI-TAV (I) TO SAVING-MASOFI-RH (I) …
MOVE SAVING-LIFHISHNIF TO RESHUMA.                                    ← חזרה לנקודת ההתחלה
MOVE 1 TO FMESH-AFTER-NIF.
MOVE 0 TO FBPENSIA FIPENSIA BZIKB-140 IZIKB-240 BAMIT-AZMAI IAMIT-AZMAI ODEF135 ODEF180.
GO TO HISHMESH-SHAHAR.
```

- **`MHS-KIZUZ-MHS`, `SW-IKIZUZ-MHS` ו־`BMAS-AFTER-MHS` אף פעם לא מקבלים ערך** — אין בקוד שום כתיבה אליהם. הענף הזה (ואותו ענף במאוחד, שורה 11566) לא רץ. (נמצא בקריאת הקוד; לא נבדק בריצה.)
- **השדות שמאופסים בסוף** נמצאים מחוץ ל־`RESHUMA`, ולכן `MOVE SAVING-LIFHISHNIF TO RESHUMA` לא מחזיר אותם. המאוחד משחזר רק חלק מהם — ראו (ה).
- **`FMESH-AFTER-NIF` = 1** — "המאוחד בא אחרי הנפרד". שני מקומות בודקים אותו כדי לא לעשות פעמיים שינוי שכבר נעשה: `GEMYAHID` (שורה 12256 — מדלגת על קביעת האחוזים הבסיסיים) ו־`MISUI-HON` (שורות 13875, 13909 — לא מחלקת שוב את `MAS-GAG-TAV` ולא מפחיתה ממנו שוב את הפטור; השדה נמצא מחוץ ל־`RESHUMA` ושונה כבר במעבר הנפרד).

**(ה) שני קודים שהולכים לאיבוד בדרך למאוחד.** (למה `FBPENSIA` צריך שחזור בכלל — [863](863-chishuv-zik-bgemel.md) (ו).) `FBPENSIA`, `FIPENSIA`, `BAMIT-AZMAI`, `IAMIT-AZMAI` מאופסים כאן ו**משוחזרים** בתחילת המאוחד מ־`E-…` (שורות 9665–9668). אבל `BZIKB-140` ו־`IZIKB-240` (קודים 140 ו־240) מאופסים ו**לא** משוחזרים. לכן, כשהמאוחד בא אחרי הנפרד, `CHISHUV-ZIK-BGEMEL` לא רואה את שני הקודים האלה — אבל כשהמאוחד מגיע ישר (סוג 2 או 7), הוא כן רואה אותם. **נראה כמו הבדל לא מכוון** בין שני המסלולים; כדאי לבדוק מול דרישה. (נמצא בקריאת הקוד; לא נבדק בריצה.) · רשום גם ב־[ממצאים](76-findings.md) (מ2).

## מה יישבר אם תשנו

- **שני עותקים של מנוע היחיד.** כל שינוי ב־841–846 צריך להיעשות גם כאן, פעמיים — ופעם נוספת במאוחד.
- **`RESHUMA` היא גם נתוני עבודה.** הוספת שדה עבודה **מחוץ** ל־`RESHUMA` שהמנוע הנפרד משנה — תחייב איפוס ושחזור ידני, כמו `FBPENSIA`. שדה **בתוך** `RESHUMA` יחזור לבד.
- **השכבות נדחסות לפי בעלות.** הנחה שנספח `I` נמצא בשורה `16 − I` נכונה במנוע היחיד בלבד — לא כאן.
- **`SW-NIFRAD`** חייב להיות 2 במעבר הראשון ו־1 בשני: `MASROUT` (קיבוץ), `MISUI-HON` (בעלות) ו־`MASHON-TELEM` תלויים בו.
- **`SAVING-MASNIF` הוא לפני זיכוי מס זר.** ההשוואה ב־[849](849-hashvaa.md) משתמשת בו.

## קישורים

[EX-SIKUMHACH](840-ex-sikumhach.md) (הניתוב) · [מנוע היחיד: 841](841-hishyahid-shahar.md) · [842](842-bef-b-sha.md) · [844](844-zik-family.md) · [845](845-hishuv-hanacha.md) · [846](846-matan-knasot.md) · [HISHMESH-SHAHAR](848-hishmesh-shahar.md) (מה אחר כך) · [ההשוואה](849-hashvaa.md) · [הכנות המסלול](836-hachanot-maslulim.md) · [חלק 5 §2](25-separate-joint-engines.md#2-מנוע-החישוב-הנפרד--hishnif-shahar) · *[מדריך שינוי](73-change-guide.md)*.

<!-- nav:start -->

---

**הקודם:** [MATAN-KNASOT / HAFHET / SIKBAS-SHA — סיום מנוע היחיד](846-matan-knasot.md) · [תוכן העניינים](../README.md#תוכן-העניינים) · **הבא:** [HISHMESH-SHAHAR — המנוע המאוחד](848-hishmesh-shahar.md)

<!-- nav:end -->
