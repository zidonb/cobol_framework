---
title: GEMYAHID / GEMNIFW — ניכוי גמל ופנסיה
level: רמה 4 · משפחה · שגרות עזר
group: רמה 4 — פסקאות
order: 862
---

# `GEMYAHID` / `GEMNIFW` — ניכוי גמל ופנסיה

> **📍 מיקום בקוד**
> לרשום: `GEMYAHID` (12236) → `GEMYAHID73` (12255) → `HEMGEM1` (12267) → `HEMGEM2` (12270) → `HEMGEM3` (12346) → `HEMGEM4` (12373) → `GO TO` אל `GEMYAHIDX` (12237) → `GEMYAHIDSF` (12254). ענף צדדי: `HISHUV4AHUZ` (12389). תיקון "עמית מוטב": `BGEM-TIKUN152` (12566).
> לבן/בת הזוג: `GEMNIFW` (12544) → `GEMNIFW73` (12408) → `HEMGEMW1`…`HEMGEMW3` (12422–12543) → `GEMNIFWX` (12547) → `GEMNIFWSF` (12564); תיקון: `IGEM-TIKUN152` (12635).
> נקראת **ראשונה** בכל מנוע: `PERFORM GEMYAHID THRU GEMYAHIDSF` (4725, 8321, 9677, 11621); `PERFORM GEMNIFW THRU GEMNIFWSF` (7016, 9784). בנוסף, `PERFORM HEMGEM2` לבד (5642 ובעותקים) ו־`PERFORM HEMGEMW1` לבד (7802) — לפני זיכוי הגמל ([863](863-chishuv-zik-bgemel.md)).

## התפקיד — מה היא עושה ולמה

השגרה מחשבת כמה מההפקדות לקופת גמל לקצבה מותר **לנכות** מההכנסה (החלק שמעבר — יקבל זיכוי ב־[863](863-chishuv-zik-bgemel.md)). התוצאה נכנסת ל־`NIKMAV` (או `NIKWIFMON`) לפני כל ניכוי אחר.

בדרך היא בונה שני סכומים שהרבה קוד אחר משתמש בהם:

- **`BWORK`** — הכנסה מעבודה (שכר, מחקר, משמרות).
- **`BNOWORK`** — הכנסה שלא מעבודה (שכירות, ריבית, דיבידנד, רווחי הון, פטנט …).

מהם נגזרות התקרות: כמה מהניכוי מותר על הכנסה מעבודה שלא בוטחה, וכמה על הכנסה שלא מעבודה.

## איפה זה יושב בתמונה הגדולה

```mermaid
graph TD
  E["כל מנוע · ראשון"] --> G["GEMYAHID · GO TO GEMYAHID73"]
  G --> R["GEMYAHID73 · אחוזים בסיסיים · מדולג אם FMESH-AFTER-NIF"]
  R --> A["HEMGEM1 · מעל גיל 50: אחוזים גבוהים יותר"]
  A --> W["HEMGEM2 · BWORK · BNOWORK · תקרות"]
  W --> C["HEMGEM3 · ניכוי לעבודה TAGWORK · לשלא־עבודה KIZNOWORK"]
  C -->|"הפקדה גבוהה"| X["HISHUV4AHUZ · תוספת לקצבה"]
  C --> T["HEMGEM4 · T1 = עד מה שהופקד"]
  X --> T
  T -->|"GO TO"| GX["GEMYAHIDX · עמית מוטב? BGEM-TIKUN152"]
  GX --> N["BGEMEL → NIKMAV"]
  N --> L["GIVELEUMIB · 841 · משתמש ב־BWORK / BNOWORK"]
```

## מה נכנס ומה יוצא

- **נכנס:** `BZIKA` ו־`BKIZVA-152` (שניהם קוד 135 — הפקדות לקופת גמל לקצבה); `SADE244` (הכנסה מבוטחת); `BMAVIDKIZVA` (248 — הפקדות מעביד), `FBPENSIA` (045), `BAMIT-AZMAI` (268); `SW-BILUZ-MUTAV` (233 — "חישוב שלא כעמית מוטב"); כל שדות ההכנסה של `BWORK` / `BNOWORK`; `YEARB`; `FMESH-AFTER-NIF`.
- **יוצא:** `BGEMEL` — הניכוי שנבחר (כותב **על** השדה); `NIKMAV` += הניכוי; `BWORK`, `BNOWORK`, `BWORKMEZ`, `BNOWORKMEZ`, `BHACHMEVUTACHAT`, `BHACHLOMEVUTACHAT`, `BHACHNOMEVUTACHAT`, `BHACHMEZ-W`/`-NW`; `SADE31`, `SADE35`, `SADE3135`; `SW-B152`, `SW-BGEM152`; `BZIKA` מאופס.

| קבוע | ערך | שורה | שימוש |
|---|---|---|---|
| `TIKHACHMEZ-W` / `TIKHACHMEZ-W-M` | 106,800 | 1664–1665 | תקרת הכנסה מעבודה מזכה |
| `TIKHACHMEZ-NW` | 151,200 | 1616 | תקרת הכנסה מזכה כוללת |
| `TIKHACHNOS` | 267,000 | 1666 | תקרה להכנסה שלא בוטחה |
| `TIKHAFGEM152` | 20,258 | 1668 | מעליה — חישוב "עמית מוטב" |
| `AHUZGEM152` | 11 | 1670 | אחוז במסלול "עמית מוטב" |
| אחוזים בקוד (‰) | 50 / 70 / 40 / 120 | 12257–12260 | 5% עבודה, 7% שלא־עבודה, 4% תוספת, 12% סף; מעל גיל 50 — 7.5% / 10.5% |

## הקוד, מוסבר

**(א) הכניסה קופצת קדימה.** `GEMYAHID. GO TO GEMYAHID73.` — הפסקה הראשונה רק קופצת. `GEMYAHIDX`, שנמצאת מיד אחריה, היא **הסוף** של החישוב, ומגיעים אליה ב־`GO TO` מ־`HEMGEM4`. כך כל החישוב נשאר בתוך טווח ה־`PERFORM GEMYAHID THRU GEMYAHIDSF`, למרות שהוא כתוב "אחרי" הסוף.

**(ב) אחוזים.** `GEMYAHID73` קובעת את האחוזים הבסיסיים ואת `TIKAHOZWORK47` (5% מ־106,800). אם `FMESH-AFTER-NIF` = 1 (מאוחד אחרי נפרד) היא מדולגת — האחוזים כבר נקבעו. `HEMGEM1`: מעל גיל 50 — 7.5% / 10.5%.

**(ג) בסיסי ההכנסה — `HEMGEM2`.**

`📄 SHSHAZ22-Karin.TXT · שורה 12270`

```cobol
HEMGEM2.  MOVE SADE244 TO BHACHMEVUTACHAT.                        ← הכנסה מבוטחת (244)
          COMPUTE BWORK = BHACHMEHKAR + BHACHAVODA + BMISHMAROT - BSHLITA + BZMICHA011.
          COMPUTE BNOWORK = BHACHNEHES + BHACHKAVIL + BSHLITA + … + SACH-REALI-MESHUT
                          + SACH-INF-MESHUT + BMAFT + … + SACH-SHINUY-REALI-MESHUT.
          IF BNOWORK < 0   SUBTRACT BNOWORK FROM BWORK   MOVE 0 TO BNOWORK.
          COMPUTE BWORKMEZ = BWORK.   IF BWORKMEZ > TIKHACHMEZ-W …       ← עד 106,800
          COMPUTE BNOWORKMEZ = TIKHACHMEZ-NW - BWORKMEZ.  …               ← היתרה עד 151,200
          …  BHACHLOMEVUTACHAT = min(BWORK, 267,000) − מבוטחת, עד 106,800
```

**(ד) הניכוי — `HEMGEM3` / `HEMGEM4`.**

`📄 SHSHAZ22-Karin.TXT · שורה 12349`

```cobol
COMPUTE BKIZVA-153 = BKIZVA-152 + BMAVIDKIZVA + FBPENSIA + BAMIT-AZMAI.
IF BKIZVA-153 < TIKHAFGEM152  MOVE 0 TO SW-B152  ELSE  MOVE 1 TO SW-B152.
MOVE BGEMEL TO SADE31.   MOVE BZIKA TO SADE35 SADOT-35135.
ADD SADE31 SADE35 GIVING SADE3135.                               ← מה שהופקד
COMPUTE TAGWORK = AHOZWORK47 * BHACHLOMEVUTACHAT / 1000.         ← 5% מעבודה שלא בוטחה
COMPUTE KIZNOWORK = AHOZNOWORK47 * BNOWORKMEZ / 1000.            ← 7% משלא־עבודה
…
HEMGEM4.  ADD SADE31 SADE35 GIVING T1.
          IF SADE3135 < T1   MOVE SADE3135 TO T1.                ← לא יותר ממה שהופקד
          GO TO GEMYAHIDX.
```

אם ההפקדה גבוהה מ־`KIZNOWORK`, `HISHUV4AHUZ` מוסיפה עד 4% (6% מעל גיל 50) נוספים — "תוספת גמל מקצבה" (הערה בשורה 12388).

**(ה) "עמית מוטב" — `GEMYAHIDX`.** אם ההפקדות לקצבה (`BKIZVA-153`) הן לפחות 20,258, `BGEM-TIKUN152` מחשבת סכום חלופי (`BGEMEL152`): 11% מההכנסה שלא בוטחה (עד ההפקדה בקוד 135, `BKIZVA-152`), ועוד חלק מההכנסה הנוספת, עד מה שהופקד מעל 20,258. ואז:

| `SW-B152` | `SW-BILUZ-MUTAV` (קוד 233) | הניכוי |
|---|---|---|
| 0 | — | `T1` |
| 1 | 0 | `BGEMEL152` ("עמית מוטב") |
| 1 | 2 | `T1` (ביקש חישוב רגיל) |
| 1 | **כל ערך אחר** | **אין ניכוי** — אף אחד משני התנאים לא מתקיים |

השורה האחרונה: אם קוד 233 מגיע עם ערך שאינו 0 או 2, `BGEMEL` ו־`NIKMAV` לא משתנים בכלל. (נמצא בקריאת הקוד; לא נבדק אילו ערכים מגיעים בקוד 233.)

**(ו) שדות שלא נטענים.**

- **`BGEMEL`** לא נטען מהקלט — ה־handler של קוד 031 (`R31`, שורה 3044) בהערה. לכן `SADE31` מתחיל תמיד מ־0, וההפקדה היחידה שנספרת היא `BZIKA` (קוד 135). `BGEMEL` משמש בפועל כשדה **פלט** — הניכוי שנבחר.
- **קוד 135 נטען לשלושה שדות** (`R135`, שורה 3060): `BZIKA` (ההפקדה), `EZ-NIKBAAL135` ו־`BKIZVA-152`. כך `BKIZVA-153` = קוד 135 + 248 + 045 + 268. בטופס מקוצר (137) שלושתם מאופסים ב־`AZMAI-GV` (שורה 4157).

**(ז) בן/בת הזוג — `GEMNIFW`.** אותו מבנה עם שדות `I…`, `SADE245`, `SW-I152`, `SW-IILUZ-MUTAV`, `YEARI`, ותוצאה ב־`IGEMEL` ו־`NIKWIFMON`. ההבדל היחיד: `GEMNIFW73` **לא** בודקת את `FMESH-AFTER-NIF`.

## מה יישבר אם תשנו

- **מבנה ה־`GO TO`.** החישוב כתוב "אחרי" `GEMYAHIDSF` וחוזר אליו ב־`GO TO GEMYAHIDX`. תווית חדשה באמצע, או `GO TO` שלא חוזר, יוציאו את ה־`PERFORM` מהטווח — והתוכנית תמשיך לרוץ ממקום לא צפוי.
- **`PERFORM HEMGEM2` לבד** (לפני זיכוי הגמל) מחשב מחדש את `BWORK` / `BNOWORK`. שינוי ב־`HEMGEM2` משפיע על שני המקומות, ופסקה שתתווסף לפני `HEMGEM3` תיכנס לביצוע הזה.
- **`BWORK` / `BNOWORK`** הם הבסיס לתקרת הביטוח הלאומי ([841](841-hishyahid-shahar.md)) ולתקרות זיכוי הגמל ([863](863-chishuv-zik-bgemel.md)). רשימת ההכנסות ב־`BNOWORK` היא רשימה שלישית של "סוגי הכנסה" שצריך לתחזק (ראו [831](831-sikum-revahon.md) על הצוברים הכפולים).
- **כל הקבועים בטבלה** הם ערכי שנה; האחוזים 50/70/40/120 כתובים כמספרים בקוד.
- **`BZIKA` מאופס** בתוך `HEMGEM3`. הקריאה השנייה (במאוחד) מקבלת אותו שוב רק כי `BZIKA` בתוך `RESHUMA` ([849](849-hashvaa.md)).

## קישורים

[HISHYAHID-SHAHAR](841-hishyahid-shahar.md) (מי קורא, ומה בא אחרי) · [CHISHUV-ZIK-BGEMEL](863-chishuv-zik-bgemel.md) (הזיכוי על מה שלא נוכה) · [HISHNIF-SHAHAR](847-hishnif-shahar.md) / [HISHMESH-SHAHAR](848-hishmesh-shahar.md) (שחזור שדות הפנסיה) · [נספח א׳](90-appendix-field-codes.md) (031, 045, 135, 233, 244, 248, 268) · *[מדריך שינוי](73-change-guide.md)*.

<!-- nav:start -->

---

**הקודם:** [HACH-LHD — שמירת שורה בשומה](861-hach-lhd.md) · [תוכן העניינים](../README.md#תוכן-העניינים) · **הבא:** [CHISHUV-ZIK-BGEMEL / -IGEMEL — זיכוי על הפקדות לקצבה וביטוח](863-chishuv-zik-bgemel.md)

<!-- nav:end -->
