---
title: קודי פלט — מתוך הקוד
level: נספח ב׳ · נוצר מהקוד
group: נספחים
order: 92
---

# SHSHAZ22 — קודי פלט: מה התוכנית כותבת בפועל

> **מסמך זה נוצר אוטומטית** על ידי `tools/analyze.py` מתוך קוד המקור ומתוך [נספח ב׳](91-appendix-output-codes.md). אין לערוך אותו ידנית. הריצו מחדש את הכלי אחרי שינוי בקוד או ב[נספח ב׳](91-appendix-output-codes.md), ואחר כך את `build.py`.

## איך נבנה הדף

[נספח ב׳](91-appendix-output-codes.md) מתחיל מהמילון הרשמי ושואל "מה המשמעות של קוד N". הדף הזה מתחיל מהקוד ושואל "אילו קודים התוכנית יכולה לרשום ליומן, איפה, ואיזה סכום לצידם". הכלי מוצא ארבע דרכים לכתוב ל־`KHD (NIGHD)`:

1. **קבוע** — `MOVE 836 TO KHD (NIGHD)`.
2. **בסיס + n** — `COMPUTE KHD (NIGHD) = SW-TAB + 18`. הבסיס הוא ה־`MOVE … TO SW-TAB` האחרון לפני השורה (600 או 700). בשגרות שאחרי המנועים (משורה 12070) הבסיס תלוי במי שקרא, ולכן נרשמים שניהם.
3. **שכבת מס** — `TABMAS-LHD` רושמת את המס של כל שכבה, לפי `SW-TAB` או `SW-TAB-NEW` (630/730) ומספר השכבה.
4. **הד של קלט** — `HACH-LHD` רושמת את קוד הקלט עצמו (`IN-NIG-COD`), ו־`HACH-LHD-CHUL` את קוד הקלט של חו״ל. קוד נחשב מהודהד אם ה־handler שלו (`Rnnn` / `Cnnn`, אחד לכל קוד — [813](813-rnnn-handlers.md), [814](814-teina-chul.md)) מבצע את השגרה.

**הסכום** הוא מה שמועבר ל־`SHD (NIGHD)` באותה שורת יומן — לפני הקוד או אחריו. כשאין משמעות במילון, הוא הרמז הטוב ביותר.

**המשמעות** מועתקת מהמילון הרשמי, או מהטבלה של [נספח ב׳](91-appendix-output-codes.md) (מסומן *([נספח ב׳](91-appendix-output-codes.md))*). כשהיא לא מתאימה לסכום — למשל 032, שהמילון קורא לו "רווח של מוסד כספי" והתוכנית רושמת בו `BRIPUY` — **הסכום קובע**: מספר קוד פלט לא תמיד נושא את המשמעות של אותו מספר בטופס ([נספח ב׳](91-appendix-output-codes.md)).

> **מגבלה:** הכלי קורא את הקוד, לא מריץ אותו. קוד ברשימה הוא קוד ש**יכול** להירשם; אם הוא נרשם בפועל תלוי בתנאים שסביב השורה. סכום שהוא ביטוי (`AVODA-GV * (-1)`) מוצג כמו שהוא.

## סיכום

| | קודים |
|---|---:|
| נכתבים כקבוע | 172 |
| נכתבים כבסיס + n | 58 |
| נכתבים כשכבת מס | 42 |
| **סך הקודים שנכתבים ישירות** | **272** |
| מהם **בלי משמעות** במילון הרשמי או בטבלה של [נספח ב׳](91-appendix-output-codes.md) | **146** |
| קודי קלט שמהודהדים (`R` / `C`) | 189 / 63 |
| קודים במילון הרשמי | 235 |
| מהם שהתוכנית לא כותבת בשום דרך | 32 |

## בדיקת הטבלה בנספח ב׳

הטבלה "קודי הנמקה מחושבים" ב[נספח ב׳](91-appendix-output-codes.md) נכתבה ביד. הכלי משווה כל שורה בה לקוד: שהקוד הוא 600 + n, ש־`SW-TAB + n` קיים, שהשדות שהתיאור מזכיר הם הסכום שנרשם, ושהשיעור שבתיאור מופיע בנוסחה.

✅ כל 31 השורות תואמות לקוד.

**לא כל n נכתב בשני הבסיסים.** במעבר של בן/בת הזוג בחישוב הנפרד (בסיס 700) לא נכתבים: 719, 720, 750, 751 — הם נכתבים רק בבסיס 600. ההסבר ב[נספח ב׳](91-appendix-output-codes.md).

## כל הקודים שנכתבים ישירות

לכל קוד: איך הוא נכתב, איפה (פסקה ושורה, ואחריהם הדף שמסביר את המקום), הסכום שלצידו, והמשמעות. "אין במילון" = הקוד לא מופיע במילון הרשמי, ולכן הסכום הוא הרמז היחיד.

| קוד | איך | נכתב ב־ (ודף ההסבר) | הסכום | משמעות |
|---|---|---|---|---|
| 001 | קבוע | `HISH-KERENH` 14565 · [834](834-hish-kerenh.md) | `BCOR-ATZMAI` | **אין במילון** |
| 002 | קבוע | `HISH-KERENH` 14662 · [834](834-hish-kerenh.md) | `ICOR-ATZMAI` | **אין במילון** |
| 007 | קבוע | `HISH-KERENH` 14570 · [834](834-hish-kerenh.md) | `BCOR-IDUD` | **אין במילון** |
| 013 | קבוע | `HISH-KERENH` 14667 · [834](834-hish-kerenh.md) | `ICOR-IDUD` | **אין במילון** |
| 030 | קבוע | `NETUNEY-MAKOR-LHD` 13951 · [815](815-sof-teina.md) | `BLEUMI` | דמי ביטוח לאומי |
| 031 | קבוע | `NETUNEY-MAKOR-LHD` 13945 · [815](815-sof-teina.md) | `BGEMEL` | **אין במילון** |
| 032 | קבוע | `NETUNEY-MAKOR-LHD` 13968 · [815](815-sof-teina.md) | `BRIPUY` | רווח של מוסד כספי |
| 035 | קבוע | `NETUNEY-MAKOR-LHD` 13949 · [815](815-sof-teina.md) | `BZIKA` | **אין במילון** |
| 036 | קבוע | `NETUNEY-MAKOR-LHD` 13956 · [815](815-sof-teina.md) | `BZIKB` | לביטוח חיים |
| 038 | קבוע | `NETUNEY-MAKOR-LHD` 13966 · [815](815-sof-teina.md) | `BZIKSP` | **אין במילון** |
| 045 | קבוע | `NETUNEY-MAKOR-LHD` 13960 · [815](815-sof-teina.md) | `FBPENSIA` | לקצבה כ"עמית שכיר" |
| 050 | קבוע | `HACH-LHD-RECHUSH` 15342 · [867](867-hach-lhd-rechush.md) | `BHACH35-050` | ריבית על ניירות ערך ומניות הניתנות לפדיון (החלק החייב בשיעור זה) - מס בשיעור של 35% |
| 052 | קבוע | `HACH-LHD-RECHUSH` 15220 · [867](867-hach-lhd-rechush.md) | `IHACH35-052` | ריבית על ניירות ערך ומניות הניתנות לפדיון (החלק החייב בשיעור זה) - מס בשיעור של 35% |
| 053 | קבוע | `HACH-LHD-RECHUSH` 15416 · [867](867-hach-lhd-rechush.md) | `BHACHMUGBAL` | **אין במילון** |
| 055 | קבוע | `HACH-LHD-RECHUSH` 15336 · [867](867-hach-lhd-rechush.md) | `BHACHDIV30-055` | דיבידנד לבעל מניות מהותי והכנסות אחרות |
| 057 | קבוע | `HACH-LHD-RECHUSH` 15422 · [867](867-hach-lhd-rechush.md) | `BPTORMK` | **אין במילון** |
| 059 | קבוע | `HACH-LHD-RECHUSH` 15159 · [867](867-hach-lhd-rechush.md) | `EZ-NEHES059` | מנכס בית |
| 060 | קבוע | `HACH-LHD-RECHUSH` 15414 · [867](867-hach-lhd-rechush.md) | `BDIVIDEND` | ריבית על ניירות ערך |
| 061 | קבוע | `HACH-LHD-RECHUSH` 15420 · [867](867-hach-lhd-rechush.md) | `BPATENT` | פטנט או הכנסה לאחר פטירה |
| 065 | קבוע | `HACH-LHD-RECHUSH` 15412 · [867](867-hach-lhd-rechush.md) | `BMAFT` | דמי מפתח |
| 067 | קבוע | `HACH-LHD-RECHUSH` 15354 · [867](867-hach-lhd-rechush.md) | `BHACHRIB20-067` | ריבית על ניירות ערך |
| 068 | קבוע | `HISH-OVDAN-KOSHER` 14258 · [833](833-hish-ovdan-kosher.md) | `SADE068` | הכנסה מעבודה במשמרות בתעשייה |
| 069 | קבוע | `HISH-OVDAN-KOSHER` 14473 · [833](833-hish-ovdan-kosher.md) | `SADE069` | הכנסה מעבודה במשמרות בתעשייה |
| 074 | קבוע | `HACH-LHD-RECHUSH` 15348 · [867](867-hach-lhd-rechush.md) | `BHACHRIB10-074` | ריבית על ניירות ערך |
| 076 | קבוע | `HEM-HISH` 16003, `HEM-HISH` 16007 · [838](838-hishuv-ptorim.md) | `BHACHRIB10-076` | ריבית על פקדונות ותוכניות חיסכון |
| 078 | קבוע | `HEM-HISH` 15989, `HEM-HISH` 15993 · [838](838-hishuv-ptorim.md) | `BHACHRIB15-078` | ריבית על פקדונות ותכניות חיסכון |
| 080 | קבוע | `NETUNEY-MAKOR-LHD` 13977 · [815](815-sof-teina.md) | `IZIKA` | **אין במילון** |
| 081 | קבוע | `NETUNEY-MAKOR-LHD` 13984 · [815](815-sof-teina.md) | `IZIKB` | לביטוח חיים |
| 082 | קבוע | `NETUNEY-MAKOR-LHD` 13992 · [815](815-sof-teina.md) | `IZIKSP` | **אין במילון** |
| 084 | קבוע | `NETUNEY-MAKOR-LHD` 13973 · [815](815-sof-teina.md) | `IGEMEL` | **אין במילון** |
| 086 | קבוע | `NETUNEY-MAKOR-LHD` 13988 · [815](815-sof-teina.md) | `FIPENSIA` | לקצבה כ"עמית שכיר" |
| 089 | קבוע | `NETUNEY-MAKOR-LHD` 13979 · [815](815-sof-teina.md) | `ILEUMI` | דמי ביטוח לאומי |
| 099 | קבוע | `HISH-OVDAN-KOSHER` 14253 · [833](833-hish-ovdan-kosher.md) | `BCOR-SHLITA` | **אין במילון** |
| 110 | קבוע | `HISH-OVDAN-KOSHER` 14468 · [833](833-hish-ovdan-kosher.md) | `ICOR-SHLITA` | **אין במילון** |
| 115 | קבוע | `HACH-LHD-RECHUSH` 15404 · [867](867-hach-lhd-rechush.md) | `MILUIM-115` | סה"כ הוצאות עודפות |
| 126 | קבוע | `HEM-HISH` 16017, `HEM-HISH` 16021 · [838](838-hishuv-ptorim.md) | `BHACHRIB20-126` | ריבית על פקדונות ותכניות חיסכון |
| 141 | קבוע | `HACH-LHD-RECHUSH` 15331 · [867](867-hach-lhd-rechush.md) | `BHACHDIV25-141` | דיבידנד ורווח ממניות |
| 142 | קבוע | `HEM-HISH` 16031, `HEM-HISH` 16035 · [838](838-hishuv-ptorim.md) | `BHACHRIB25-142` | ריבית על פקדונות ותכניות חיסכון |
| 149 | קבוע | `HISH-OVDAN-KOSHER` 14243 · [833](833-hish-ovdan-kosher.md) | `SADE149` | הכנסה ממפעל מאושר בחקלאות - בן זוג רשום |
| 150 | קבוע | `HISH-KERENH` 14550 · [834](834-hish-kerenh.md) | `BESEK150` | הכנסה חייבת מיגיעה אישית מעסק או משלח יד |
| 151 | קבוע | `NETUNEY-MAKOR-LHD` 14008 · [815](815-sof-teina.md) | `BHACHLOKAVIL` | **אין במילון** |
| 152 | קבוע | `NETUNEY-MAKOR-LHD` 14010 · [815](815-sof-teina.md) | `BHACHLONIHEL` | **אין במילון** |
| 157 | קבוע | `HACH-LHD-RECHUSH` 15359 · [867](867-hach-lhd-rechush.md) | `BHACHRIB25-157` | ריבית על ניירות ערך |
| 158 | קבוע | `HISH-OVDAN-KOSHER` 14233 · [833](833-hish-ovdan-kosher.md) | `BAV158` | הכנסה ממשכורת/משכר עבודה |
| 159 | קבוע | `HACH-LHD-RECHUSH` 15164 · [867](867-hach-lhd-rechush.md) | `EZ-NEHES159` | מ"חברת בית" |
| 162 | קבוע | `NETUNEY-MAKOR-LHD` 14012 · [815](815-sof-teina.md) | `BHACHLONIHELB` | **אין במילון** |
| 167 | קבוע | `HACH-LHD-RECHUSH` 15179 · [867](867-hach-lhd-rechush.md) | `EZ-RIBIT167` | הכנסות אחרות שאינן מיגיעה אישית |
| 169 | קבוע | `HISH-OVDAN-KOSHER` 14458 · [833](833-hish-ovdan-kosher.md) | `SADE169` | הכנסה ממפעל מאושר בחקלאות - בן/בת זוג |
| 170 | קבוע | `HISH-KERENH` 14647 · [834](834-hish-kerenh.md) | `IESEK170` | הכנסה חייבת מיגיעה אישית מעסק או משלח יד |
| 171 | קבוע | `NETUNEY-MAKOR-LHD` 14022 · [815](815-sof-teina.md) | `IHACHLOKAVIL` | **אין במילון** |
| 172 | קבוע | `HISH-OVDAN-KOSHER` 14448 · [833](833-hish-ovdan-kosher.md) | `IAV172` | הכנסה ממשכורת/משכר עבודה |
| 173 | קבוע | `HACH-LHD-RECHUSH` 15364 · [867](867-hach-lhd-rechush.md) | `DIVMUADAF-173` | דיבידנד ממפעל מועדף |
| 174 | קבוע | `HACH-LHD-RECHUSH` 15369 · [867](867-hach-lhd-rechush.md) | `DIVZARA-174` | דיבידנד רעיוני לבעל שליטה בחמי"ז |
| 175 | קבוע | `NETUNEY-MAKOR-LHD` 14024 · [815](815-sof-teina.md) | `IHACHLONIHEL` | **אין במילון** |
| 178 | קבוע | `NETUNEY-MAKOR-LHD` 14026 · [815](815-sof-teina.md) | `IHACHLONIHELB` | **אין במילון** |
| 194 | קבוע | `HISH-OVDAN-KOSHER` 14248 · [833](833-hish-ovdan-kosher.md) | `SADE194` | תקבולים והחזרים חייבי מס |
| 196 | קבוע | `HISH-OVDAN-KOSHER` 14463 · [833](833-hish-ovdan-kosher.md) | `SADE196` | תקבולים והחזרים חייבי מס |
| 200 | קבוע | `HISH-KERENH` 14560 · [834](834-hish-kerenh.md) | `SADE200` | **אין במילון** |
| 225 | קבוע | `HACH-LHD-RECHUSH` 15389 · [867](867-hach-lhd-rechush.md) | `HACHDIRA225` | הכנסה משכר דירה בחו"ל |
| 227 | קבוע | `HACH-LHD-RECHUSH` 15394 · [867](867-hach-lhd-rechush.md) | `HACHHIMUR227` | הכנסה מהימורים, הגרלות ופרסים |
| 232 | קבוע | `NETUNEY-MAKOR-LHD` 13970 · [815](815-sof-teina.md) | `IRIPUY` | להחזקת בן משפחה במוסד |
| 250 | קבוע | `HISH-KERENH` 14555 · [834](834-hish-kerenh.md) | `SADE250` | תקבולים והחזרים חייבי מס |
| 254 | קבוע | `HACH-LHD-RECHUSH` 15427 · [867](867-hach-lhd-rechush.md) | `NISPACHIM-B` | **אין במילון** |
| 267 | קבוע | `HACH-LHD-RECHUSH` 15169 · [867](867-hach-lhd-rechush.md) | `EZ-RIBIT267` | **אין במילון** |
| 270 | קבוע | `HISH-KERENH` 14652 · [834](834-hish-kerenh.md) | `SADE270` | תקבולים והחזרים חייבי מס |
| 300 | קבוע | `HISH-KERENH` 14657 · [834](834-hish-kerenh.md) | `SADE300` | **אין במילון** |
| 301 | קבוע | `HACH-LHD-RECHUSH` 15184 · [867](867-hach-lhd-rechush.md) | `HACBAIT-301` | מנכס בית |
| 302 | קבוע | `HACH-LHD-RECHUSH` 15189 · [867](867-hach-lhd-rechush.md) | `HACBAIT-302` | מ"חברת בית" |
| 303 | קבוע | `HACH-LHD-RECHUSH` 15194 · [867](867-hach-lhd-rechush.md) | `HACRIB-303` | **אין במילון** |
| 304 | קבוע | `HACH-LHD-RECHUSH` 15199 · [867](867-hach-lhd-rechush.md) | `HACRIB-304` | מחברה משפחתית |
| 305 | קבוע | `HACH-LHD-RECHUSH` 15204 · [867](867-hach-lhd-rechush.md) | `HACRIB-305` | הכנסות אחרות שאינן מיגיעה אישית |
| 308 | קבוע | `HACH-LHD-RECHUSH` 15226 · [867](867-hach-lhd-rechush.md) | `IHACHRIB10-308` | ריבית על ניירות ערך - בן/בת זוג |
| 310 | קבוע | `HACH-LHD-RECHUSH` 15241 · [867](867-hach-lhd-rechush.md) | `IMAFT-310` | דמי מפתח - בן/בת זוג |
| 311 | קבוע | `HACH-LHD-RECHUSH` 15246 · [867](867-hach-lhd-rechush.md) | `IDIVID-311` | ריבית על ניירות ערך |
| 312 | קבוע | `HACH-LHD-RECHUSH` 15214 · [867](867-hach-lhd-rechush.md) | `IHACHDIV30-312` | דיבידנד לבעל מניות מהותי והכנסות אחרות |
| 313 | קבוע | `HACH-LHD-RECHUSH` 15310 · [867](867-hach-lhd-rechush.md) | `HACMUG35-313` | ריבית על ניירות ערך |
| 314 | קבוע | `HACH-LHD-RECHUSH` 15315 · [867](867-hach-lhd-rechush.md) | `IPATENT-314` | פטנט או הכנסה לאחר פטירה |
| 316 | קבוע | `HEM-HISH` 16059, `HEM-HISH` 16063 · [838](838-hishuv-ptorim.md) | `IHACHRIB10-316` | ריבית על פקדונות ותוכניות חיסכון - בן/בת זוג |
| 317 | קבוע | `HEM-HISH` 16045, `HEM-HISH` 16049 · [838](838-hishuv-ptorim.md) | `IHACHRIB15-317` | ריבית על פקדונות ותכניות חיסכון |
| 320 | קבוע | `HACH-LHD-RECHUSH` 15384 · [867](867-hach-lhd-rechush.md) | `DIVMAHUTI-320` | **אין במילון** |
| 322 | קבוע | `HACH-LHD-RECHUSH` 15274 · [867](867-hach-lhd-rechush.md) | `DIVMAHUTI-322` | **אין במילון** |
| 325 | קבוע | `HACH-LHD-RECHUSH` 15252 · [867](867-hach-lhd-rechush.md) | `DIVMUADAF-325` | דיבידנד ממפעל מועדף |
| 326 | קבוע | `HEM-HISH` 16073, `HEM-HISH` 16077 · [838](838-hishuv-ptorim.md) | `IHACHRIB20-326` | ריבית על פקדונות ותכניות חיסכון |
| 328 | קבוע | `HACH-LHD-RECHUSH` 15231 · [867](867-hach-lhd-rechush.md) | `IHACHRIB20-328` | ריבית על ניירות ערך |
| 329 | קבוע | `HACH-LHD-RECHUSH` 15399 · [867](867-hach-lhd-rechush.md) | `HACHPENSIA329` | **אין במילון** |
| 335 | קבוע | `HACH-LHD-RECHUSH` 15409 · [867](867-hach-lhd-rechush.md) | `ENRGIA335` | הכנסה מהשכרת מקרקעין בהתאם לחוק אנרגיות מתחדשות |
| 336 | קבוע | `HACH-LHD-RECHUSH` 15257 · [867](867-hach-lhd-rechush.md) | `DIVZARA-336` | דיבידנד רעיוני לבעל שליטה בחמי"ז |
| 338 | קבוע | `HACH-LHD-RECHUSH` 15294 · [867](867-hach-lhd-rechush.md) | `HACHPENSIA338` | הכנסה לפי חוק חלוקה לחיסכון פנסיוני |
| 339 | קבוע | `HACH-LHD-RECHUSH` 15262 · [867](867-hach-lhd-rechush.md) | `H339` | **אין במילון** |
| 340 | קבוע | `HACH-LHD-RECHUSH` 15268 · [867](867-hach-lhd-rechush.md) | `H340` | **אין במילון** |
| 341 | קבוע | `HACH-LHD-RECHUSH` 15209 · [867](867-hach-lhd-rechush.md) | `IHACHDIV25-341` | דיבידנד ורווח ממניות |
| 342 | קבוע | `HEM-HISH` 16087, `HEM-HISH` 16091 · [838](838-hishuv-ptorim.md) | `IHACHRIB25-342` | ריבית על פקדונות ותכניות חיסכון |
| 344 | קבוע | `HACH-LHD-RECHUSH` 15279 · [867](867-hach-lhd-rechush.md) | `HACHDIRA344` | הכנסה משכר דירה למגורים/חוק אנרגיות מתחדשות |
| 345 | קבוע | `HACH-LHD-RECHUSH` 15284 · [867](867-hach-lhd-rechush.md) | `HACHDIRA345` | הכנסה משכר דירה בחו"ל |
| 346 | קבוע | `HACH-LHD-RECHUSH` 15289 · [867](867-hach-lhd-rechush.md) | `HACHHIMUR346` | הכנסה מהימורים, הגרלות ופרסים |
| 347 | קבוע | `HACH-LHD-RECHUSH` 15325 · [867](867-hach-lhd-rechush.md) | `ENRGIA347` | הכנסה מהשכרת מקרקעין בהתאם לחוק אנרגיות מתחדשות |
| 354 | קבוע | `HACH-LHD-RECHUSH` 15430 · [867](867-hach-lhd-rechush.md) | `NISPACHIM-I` | **אין במילון** |
| 355 | קבוע | `HACH-LHD-RECHUSH` 15374 · [867](867-hach-lhd-rechush.md) | `HALUKA355` | **אין במילון** |
| 356 | קבוע | `HACH-LHD-RECHUSH` 15379 · [867](867-hach-lhd-rechush.md) | `HALUKA356` | **אין במילון** |
| 357 | קבוע | `HACH-LHD-RECHUSH` 15236 · [867](867-hach-lhd-rechush.md) | `IHACHRIB25-357` | ריבית על ניירות ערך |
| 360 | קבוע | `HACH-LHD-RECHUSH` 15300 · [867](867-hach-lhd-rechush.md) | `MILUIM-360` | **אין במילון** |
| 367 | קבוע | `HACH-LHD-RECHUSH` 15174 · [867](867-hach-lhd-rechush.md) | `EZ-RIBIT367` | מחברה משפחתית |
| 501 | קבוע | `SHMIRAT-ITROT-REGILIM` 17620 · [851](851-hishuv-zikchul.md) | `ZIKMOV401` | **אין במילון** |
| 503 | קבוע | `SHMIRAT-ITROT-REGILIM` 17625 · [851](851-hishuv-zikchul.md) | `ZIKMOV403` | **אין במילון** |
| 504 | קבוע | `SHMIRAT-ITROT-REGILIM` 17630 · [851](851-hishuv-zikchul.md) | `ZIKMOVKIZVA` | **אין במילון** |
| 505 | קבוע | `SHMIRAT-ITROT-REGILIM` 17635 · [851](851-hishuv-zikchul.md) | `ZIKMOV405` | **אין במילון** |
| 506 | קבוע | `SHMIRAT-ITROT-REGILIM` 17640 · [851](851-hishuv-zikchul.md) | `ZIKMOV406` | **אין במילון** |
| 508 | קבוע | `SHMIRAT-ITROT-REGILIM` 17645 · [851](851-hishuv-zikchul.md) | `ZIKMOV408` | **אין במילון** |
| 511 | קבוע | `SHMIRAT-ITROT-MEYUCHADIM` 17593 · [851](851-hishuv-zikchul.md) | `ZIKMOV411` | **אין במילון** |
| 512 | קבוע | `SHMIRAT-ITROT-MEYUCHADIM` 17598 · [851](851-hishuv-zikchul.md) | `ZIKMOVRIB` | **אין במילון** |
| 513 | קבוע | `SHMIRAT-ITROT-MEYUCHADIM` 17603 · [851](851-hishuv-zikchul.md) | `ZIKMOVDIV` | **אין במילון** |
| 516 | קבוע | `SHMIRAT-ITROT-REGILIM` 17655 · [851](851-hishuv-zikchul.md) | `ZIKMOV416` | **אין במילון** |
| 518 | קבוע | `SHMIRAT-ITROT-REGILIM` 17660 · [851](851-hishuv-zikchul.md) | `ZIKMOV418` | **אין במילון** |
| 520 | קבוע | `SHMIRAT-ITROT-REGILIM` 17650 · [851](851-hishuv-zikchul.md) | `ZIKMOV420` | **אין במילון** |
| 522 | קבוע | `SHMIRAT-ITROT-MEYUCHADIM` 17608 · [851](851-hishuv-zikchul.md) | `ZIKMOV422` | **אין במילון** |
| 524 | קבוע | `SHMIRAT-ITROT-MEYUCHADIM` 17613 · [851](851-hishuv-zikchul.md) | `ZIKMOV424` | **אין במילון** |
| 565 | קבוע | `SHMIRAT-ITROT-MEYUCHADIM` 17588 · [851](851-hishuv-zikchul.md) | `ZIKMOV465` | **אין במילון** |
| 578 | קבוע | `HISHUV-ZIKCHUL` 17154 · [851](851-hishuv-zikchul.md) | `ZIKCHANAZ` | **אין במילון** |
| 588 | קבוע | `HISHUV-ZIKCHUL` 17284 · [851](851-hishuv-zikchul.md) | `ZIK188` | **אין במילון** |
| 598 | קבוע | `HISHUV-ZIKCHUL` 17244 · [851](851-hishuv-zikchul.md) | `ZIKCHUL` | **אין במילון** |
| 601 | שכבה 1 | `TABMAS-LHD` 13741 · [868](868-sikum-mas.md) | `MASTABB1 (1)` | **אין במילון** |
| 602 | שכבה 2 | `TABMAS-LHD` 13741 · [868](868-sikum-mas.md) | `MASTABB1 (2)` | **אין במילון** |
| 603 | שכבה 3 | `TABMAS-LHD` 13741 · [868](868-sikum-mas.md) | `MASTABB1 (3)` | **אין במילון** |
| 604 | שכבה 4 | `TABMAS-LHD` 13741 · [868](868-sikum-mas.md) | `MASTABB1 (4)` | **אין במילון** |
| 605 | שכבה 5 | `TABMAS-LHD` 13741 · [868](868-sikum-mas.md) | `MASTABB1 (5)` | **אין במילון** |
| 606 | שכבה 6 | `TABMAS-LHD` 13741 · [868](868-sikum-mas.md) | `MASTABB1 (6)` | **אין במילון** |
| 607 | שכבה 7 | `TABMAS-LHD` 13741 · [868](868-sikum-mas.md) | `MASTABB1 (7)` | **אין במילון** |
| 608 | שכבה 16 | `TABMAS-LHD` 13749 · [868](868-sikum-mas.md) | `MASTABB1 (16)` | **אין במילון** |
| 609 | שכבה 17 | `TABMAS-LHD` 13749 · [868](868-sikum-mas.md) | `MASTABB1 (17)` | **אין במילון** |
| 610 | שכבה 18 | `TABMAS-LHD` 13749 · [868](868-sikum-mas.md) | `MASTABB1 (18)` | **אין במילון** |
| 611 | שכבה 19 | `TABMAS-LHD` 13749 · [868](868-sikum-mas.md) | `MASTABB1 (19)` | **אין במילון** |
| 612 | שכבה 20 | `TABMAS-LHD` 13749 · [868](868-sikum-mas.md) | `MASTABB1 (20)` | **אין במילון** |
| 613 | שכבה 21 | `TABMAS-LHD` 13749 · [868](868-sikum-mas.md) | `MASTABB1 (21)` | **אין במילון** |
| 615 | `SW-TAB` + 15 | `BEFHEMSHECH` 5751, `BEFHEMSHECH-1` 9170, `BEFHEMSHECH-M` 11097 · [845](845-hishuv-hanacha.md), [847](847-hishnif-shahar.md), [848](848-hishmesh-shahar.md) | `AVODA-GV * (-1)` | הנחה על הכנסה מעבודה (המדרגות 10/14/20) — **ערך שלילי** *([נספח ב׳](91-appendix-output-codes.md))* |
| 616 | `SW-TAB` + 16 | `MATAN-KNASOT` 6557, `BEFHEMSHECH1-SOF` 9199, `SANK1-2` 11124 · [846](846-matan-knasot.md), [847](847-hishnif-shahar.md), [848](848-hishmesh-shahar.md) | `AVODA-GV` | קנס אי־ניהול ספרים (20% מקוד 162, 10% מקוד 152) *([נספח ב׳](91-appendix-output-codes.md))* |
| 618 | `SW-TAB` + 18 | `MATAN-KNASOT` 6623, `BEFHEMSHECH1-SOF` 9264, `SANK1-2` 11190 · [846](846-matan-knasot.md), [847](847-hishnif-shahar.md), [848](848-hishmesh-shahar.md) | `EZRA-BDIVIDEND * 0.15` | מס 15% על דיבידנד (`EZRA-BDIVIDEND`) *([נספח ב׳](91-appendix-output-codes.md))* |
| 619 | `SW-TAB` + 19 | `MATAN-KNASOT` 6628, `BEFHEMSHECH1-SOF` 9269, `SANK1-2` 11195 · [846](846-matan-knasot.md), [847](847-hishnif-shahar.md), [848](848-hishmesh-shahar.md) | `HACHMEUH123 * 0.40` | מס 40% על `HACHMEUH123` *([נספח ב׳](91-appendix-output-codes.md))* |
| 620 | `SW-TAB` + 20 | `MATAN-KNASOT` 6633, `BEFHEMSHECH1-SOF` 9274, `SANK1-2` 11200 · [846](846-matan-knasot.md), [847](847-hishnif-shahar.md), [848](848-hishmesh-shahar.md) | `HACHKABLAN128 * 0.10` | מס 10% על `HACHKABLAN128` (קוד 128) *([נספח ב׳](91-appendix-output-codes.md))* |
| 621 | `SW-TAB` + 21 | `MATAN-KNASOT` 6638, `BEFHEMSHECH1-SOF` 9279, `SANK1-2` 11205 · [846](846-matan-knasot.md), [847](847-hishnif-shahar.md), [848](848-hishmesh-shahar.md) | `HACHDIRA222 * 0.10` | מס 10% על שכר דירה למגורים (`HACHDIRA222`) *([נספח ב׳](91-appendix-output-codes.md))* |
| 622 | `SW-TAB` + 22 | `MATAN-KNASOT` 6643, `BEFHEMSHECH1-SOF` 9284, `SANK1-2` 11210 · [846](846-matan-knasot.md), [847](847-hishnif-shahar.md), [848](848-hishmesh-shahar.md) | `HACHDIRA225 * 0.15` | מס 15% על שכר דירה בחו״ל (`HACHDIRA225`) *([נספח ב׳](91-appendix-output-codes.md))* |
| 623 | `SW-TAB` + 23 | `MATAN-KNASOT` 6648, `BEFHEMSHECH1-SOF` 9289, `SANK1-2` 11215 · [846](846-matan-knasot.md), [847](847-hishnif-shahar.md), [848](848-hishmesh-shahar.md) | `HACHHIMUR227 * 0.35` | מס 35% על הימורים והגרלות (`HACHHIMUR227`) *([נספח ב׳](91-appendix-output-codes.md))* |
| 624 | `SW-TAB` + 24 | `MATAN-KNASOT` 6653, `BEFHEMSHECH1-SOF` 9294, `SANK1-2` 11220 · [846](846-matan-knasot.md), [847](847-hishnif-shahar.md), [848](848-hishmesh-shahar.md) | `EZRA-RIB15-078 * 0.15` | מס 15% על ריבית (`EZRA-RIB15-078`) *([נספח ב׳](91-appendix-output-codes.md))* |
| 625 | `SW-TAB` + 25 | `MATAN-KNASOT` 6658, `BEFHEMSHECH1-SOF` 9299, `SANK1-2` 11225 · [846](846-matan-knasot.md), [847](847-hishnif-shahar.md), [848](848-hishmesh-shahar.md) | `EZRA-RIB10-076 * 0.10` | מס 10% על ריבית (`EZRA-RIB10-076`) *([נספח ב׳](91-appendix-output-codes.md))* |
| 626 | `SW-TAB` + 26 | `MATAN-KNASOT` 6663, `BEFHEMSHECH1-SOF` 9304, `SANK1-2` 11230 · [846](846-matan-knasot.md), [847](847-hishnif-shahar.md), [848](848-hishmesh-shahar.md) | `EZRA-RIB10-074 * 0.10` | מס 10% על ריבית (`EZRA-RIB10-074`) *([נספח ב׳](91-appendix-output-codes.md))* |
| 627 | `SW-TAB` + 27 | `MATAN-KNASOT` 6668, `BEFHEMSHECH1-SOF` 9309, `SANK1-2` 11235 · [846](846-matan-knasot.md), [847](847-hishnif-shahar.md), [848](848-hishmesh-shahar.md) | `BHACHMUGBAL * 0.35` / `EZRA-BHACHMUGBAL * 0.35` | מס 35% על `BHACHMUGBAL` (קוד 053) *([נספח ב׳](91-appendix-output-codes.md))* |
| 628 | `SW-TAB` + 28 | `MATAN-KNASOT` 6673, `BEFHEMSHECH1-SOF` 9314, `SANK1-2` 11240 · [846](846-matan-knasot.md), [847](847-hishnif-shahar.md), [848](848-hishmesh-shahar.md) | `EZRA-RIB20-126 * 0.20` | מס 20% על ריבית (`EZRA-RIB20-126`) *([נספח ב׳](91-appendix-output-codes.md))* |
| 629 | `SW-TAB` + 29 | `MATAN-KNASOT` 6678, `BEFHEMSHECH1-SOF` 9319, `SANK1-2` 11245 · [846](846-matan-knasot.md), [847](847-hishnif-shahar.md), [848](848-hishmesh-shahar.md) | `EZRA-RIB20-067 * 0.20` | מס 20% על ריבית (`EZRA-RIB20-067`) *([נספח ב׳](91-appendix-output-codes.md))* |
| 630 | שכבה 8 | `TABMAS-LHD` 13745 · [868](868-sikum-mas.md) | `MASTABB1 (8)` | **אין במילון** |
| 631 | שכבה 9 | `TABMAS-LHD` 13745 · [868](868-sikum-mas.md) | `MASTABB1 (9)` | **אין במילון** |
| 632 | שכבה 10 | `TABMAS-LHD` 13745 · [868](868-sikum-mas.md) | `MASTABB1 (10)` | **אין במילון** |
| 633 | שכבה 11 | `TABMAS-LHD` 13745 · [868](868-sikum-mas.md) | `MASTABB1 (11)` | **אין במילון** |
| 634 | שכבה 12 | `TABMAS-LHD` 13745 · [868](868-sikum-mas.md) | `MASTABB1 (12)` | **אין במילון** |
| 635 | שכבה 13 | `TABMAS-LHD` 13745 · [868](868-sikum-mas.md) | `MASTABB1 (13)` | **אין במילון** |
| 636 | שכבה 14 | `TABMAS-LHD` 13745 · [868](868-sikum-mas.md) | `MASTABB1 (14)` | **אין במילון** |
| 637 | שכבה 15 | `TABMAS-LHD` 13745 · [868](868-sikum-mas.md) | `MASTABB1 (15)` | **אין במילון** |
| 650 | `SW-TAB` + 50 | `MATAN-KNASOT` 6683, `BEFHEMSHECH1-SOF` 9324, `SANK1-2` 11250 · [846](846-matan-knasot.md), [847](847-hishnif-shahar.md), [848](848-hishmesh-shahar.md) | `HACH229 * 0.70` | מס 70% על `HACH229` (קוד 229) *([נספח ב׳](91-appendix-output-codes.md))* |
| 651 | `SW-TAB` + 51 | `MATAN-KNASOT` 6688, `BEFHEMSHECH1-SOF` 9329, `SANK1-2` 11255 · [846](846-matan-knasot.md), [847](847-hishnif-shahar.md), [848](848-hishmesh-shahar.md) | `HACHNEMANUT * MASMERAVI` | מס בשיעור המרבי (47%) על `HACHNEMANUT` *([נספח ב׳](91-appendix-output-codes.md))* |
| 652 | `SW-TAB` + 52 | `MATAN-KNASOT` 6694, `BEFHEMSHECH1-SOF` 9335, `SANK1-2` 11261 · [846](846-matan-knasot.md), [847](847-hishnif-shahar.md), [848](848-hishmesh-shahar.md) | `EZRA-DIV25-141 * 0.25` | מס 25% על דיבידנד (`EZRA-DIV25-141`) *([נספח ב׳](91-appendix-output-codes.md))* |
| 653 | `SW-TAB` + 53 | `MATAN-KNASOT` 6700, `BEFHEMSHECH1-SOF` 9340, `SANK1-2` 11266 · [846](846-matan-knasot.md), [847](847-hishnif-shahar.md), [848](848-hishmesh-shahar.md) | `EZRA-DIV12-B231 * 0.12` | מס 12% על דיבידנד (`EZRA-DIV12-B231`) *([נספח ב׳](91-appendix-output-codes.md))* |
| 654 | `SW-TAB` + 54 | `MATAN-KNASOT` 6705, `BEFHEMSHECH1-SOF` 9345, `SANK1-2` 11271 · [846](846-matan-knasot.md), [847](847-hishnif-shahar.md), [848](848-hishmesh-shahar.md) | `EZRA-RIB25-157 * 0.25` | מס 25% על ריבית (`EZRA-RIB25-157`) *([נספח ב׳](91-appendix-output-codes.md))* |
| 655 | `SW-TAB` + 55 | `MATAN-KNASOT` 6710, `BEFHEMSHECH1-SOF` 9350, `SANK1-2` 11276 · [846](846-matan-knasot.md), [847](847-hishnif-shahar.md), [848](848-hishmesh-shahar.md) | `EZRA-DIV30-055 * 0.30` | מס 30% על דיבידנד (`EZRA-DIV30-055`) *([נספח ב׳](91-appendix-output-codes.md))* |
| 656 | `SW-TAB` + 56 | `MATAN-KNASOT` 6716, `BEFHEMSHECH1-SOF` 9355, `SANK1-2` 11281 · [846](846-matan-knasot.md), [847](847-hishnif-shahar.md), [848](848-hishmesh-shahar.md) | `EZRA-RIB25-142 * 0.25` | מס 25% על ריבית (`EZRA-RIB25-142`) *([נספח ב׳](91-appendix-output-codes.md))* |
| 657 | `SW-TAB` + 57 | `MATAN-KNASOT` 6569, `BEFHEMSHECH1-SOF` 9211, `SANK1-2` 11138 · [846](846-matan-knasot.md), [847](847-hishnif-shahar.md), [848](848-hishmesh-shahar.md) | `BYESEF` | מס יסף 3% (`BYESEF`) *([נספח ב׳](91-appendix-output-codes.md))* |
| 658 | `SW-TAB` + 58 | `MATAN-KNASOT` 6722, `BEFHEMSHECH1-SOF` 9360, `SANK1-2` 11285 · [846](846-matan-knasot.md), [847](847-hishnif-shahar.md), [848](848-hishmesh-shahar.md) | `EZRA-DIVMUADAF-173 * 0.20` | מס 20% על `EZRA-DIVMUADAF-173` *([נספח ב׳](91-appendix-output-codes.md))* |
| 659 | `SW-TAB` + 59 | `MATAN-KNASOT` 6728, `BEFHEMSHECH1-SOF` 9366, `SANK1-2` 11291 · [846](846-matan-knasot.md), [847](847-hishnif-shahar.md), [848](848-hishmesh-shahar.md) | `(EZRA-DIVZARA-174 * HEVMAS / 100)` | מס בשיעור `HEVMAS` (23%) על `EZRA-DIVZARA-174` *([נספח ב׳](91-appendix-output-codes.md))* |
| 660 | `SW-TAB` + 60 | `MATAN-KNASOT` 6733, `BEFHEMSHECH1-SOF` 9371, `SANK1-2` 11296 · [846](846-matan-knasot.md), [847](847-hishnif-shahar.md), [848](848-hishmesh-shahar.md) | `HACHPENSIA329 * 0.20` | מס 20% על `HACHPENSIA329` *([נספח ב׳](91-appendix-output-codes.md))* |
| 661 | `SW-TAB` + 61 | `MATAN-KNASOT` 6738, `BEFHEMSHECH1-SOF` 9376, `SANK1-2` 11301 · [846](846-matan-knasot.md), [847](847-hishnif-shahar.md), [848](848-hishmesh-shahar.md) | `ENRGIA335 * 0.31` | מס 31% על `ENRGIA335` (קוד 335) *([נספח ב׳](91-appendix-output-codes.md))* |
| 662 | `SW-TAB` + 62 | `MATAN-KNASOT` 6743, `BEFHEMSHECH1-SOF` 9381, `SANK1-2` 11306 · [846](846-matan-knasot.md), [847](847-hishnif-shahar.md), [848](848-hishmesh-shahar.md) | `EZRA-DIVMAHUTI-320 * 0.25` | מס 25% על `EZRA-DIVMAHUTI-320` *([נספח ב׳](91-appendix-output-codes.md))* |
| 663 | `SW-TAB` + 63 | `MATAN-KNASOT` 6748, `BEFHEMSHECH1-SOF` 9386, `SANK1-2` 11311 · [846](846-matan-knasot.md), [847](847-hishnif-shahar.md), [848](848-hishmesh-shahar.md) | `EZRA-HALUKA355 * 0.25` | מס 25% על `EZRA-HALUKA355` *([נספח ב׳](91-appendix-output-codes.md))* |
| 664 | `SW-TAB` + 64 | `MATAN-KNASOT` 6753, `BEFHEMSHECH1-SOF` 9391, `SANK1-2` 11316 · [846](846-matan-knasot.md), [847](847-hishnif-shahar.md), [848](848-hishmesh-shahar.md) | `EZRA-HALUKA356 * 0.30` | מס 30% על `EZRA-HALUKA356` *([נספח ב׳](91-appendix-output-codes.md))* |
| 665 | `SW-TAB` + 65 | `MATAN-KNASOT` 6758, `BEFHEMSHECH1-SOF` 9396, `SANK1-2` 11321 · [846](846-matan-knasot.md), [847](847-hishnif-shahar.md), [848](848-hishmesh-shahar.md) | `MILUIM-115 * 0.25` | מס 25% על `MILUIM-115` *([נספח ב׳](91-appendix-output-codes.md))* |
| 666 | `SW-TAB` + 66 | `MATAN-KNASOT` 6763, `BEFHEMSHECH1-SOF` 9401, `SANK1-2` 11326 · [846](846-matan-knasot.md), [847](847-hishnif-shahar.md), [848](848-hishmesh-shahar.md) | `EZRA-BHACH35-050 * 0.35` | מס 35% על `EZRA-BHACH35-050` *([נספח ב׳](91-appendix-output-codes.md))* |
| 701 | שכבה 1 | `TABMAS-LHD` 13741 · [868](868-sikum-mas.md) | `MASTABB1 (1)` | **אין במילון** |
| 702 | שכבה 2 | `TABMAS-LHD` 13741 · [868](868-sikum-mas.md) | `MASTABB1 (2)` | **אין במילון** |
| 703 | שכבה 3 | `TABMAS-LHD` 13741 · [868](868-sikum-mas.md) | `MASTABB1 (3)` | **אין במילון** |
| 704 | שכבה 4 | `TABMAS-LHD` 13741 · [868](868-sikum-mas.md) | `MASTABB1 (4)` | **אין במילון** |
| 705 | שכבה 5 | `TABMAS-LHD` 13741 · [868](868-sikum-mas.md) | `MASTABB1 (5)` | **אין במילון** |
| 706 | שכבה 6 | `TABMAS-LHD` 13741 · [868](868-sikum-mas.md) | `MASTABB1 (6)` | **אין במילון** |
| 707 | שכבה 7 | `TABMAS-LHD` 13741 · [868](868-sikum-mas.md) | `MASTABB1 (7)` | **אין במילון** |
| 708 | שכבה 16 | `TABMAS-LHD` 13749 · [868](868-sikum-mas.md) | `MASTABB1 (16)` | **אין במילון** |
| 709 | שכבה 17 | `TABMAS-LHD` 13749 · [868](868-sikum-mas.md) | `MASTABB1 (17)` | **אין במילון** |
| 710 | שכבה 18 | `TABMAS-LHD` 13749 · [868](868-sikum-mas.md) | `MASTABB1 (18)` | **אין במילון** |
| 711 | שכבה 19 | `TABMAS-LHD` 13749 · [868](868-sikum-mas.md) | `MASTABB1 (19)` | **אין במילון** |
| 712 | שכבה 20 | `TABMAS-LHD` 13749 · [868](868-sikum-mas.md) | `MASTABB1 (20)` | **אין במילון** |
| 713 | שכבה 21 | `TABMAS-LHD` 13749 · [868](868-sikum-mas.md) | `MASTABB1 (21)` | **אין במילון** |
| 715 | `SW-TAB` + 15 | `BEFHEMSHECHW` 7909 · [847](847-hishnif-shahar.md) | `AVODA-GV * (-1)` | הנחה על הכנסה מעבודה (המדרגות 10/14/20) — **ערך שלילי** *([נספח ב׳](91-appendix-output-codes.md))* — בן/בת הזוג |
| 716 | `SW-TAB` + 16 | `MATAN-KNASOT-I` 7939 · [847](847-hishnif-shahar.md) | `AVODA-GV` | קנס אי־ניהול ספרים (20% מקוד 162, 10% מקוד 152) *([נספח ב׳](91-appendix-output-codes.md))* — בן/בת הזוג |
| 718 | `SW-TAB` + 18 | `MATAN-KNASOT-I` 8001 · [847](847-hishnif-shahar.md) | `EZRA-IDIVIDEND * 0.15` | מס 15% על דיבידנד (`EZRA-BDIVIDEND`) *([נספח ב׳](91-appendix-output-codes.md))* — בן/בת הזוג |
| 721 | `SW-TAB` + 21 | `MATAN-KNASOT-I` 8006 · [847](847-hishnif-shahar.md) | `HACHDIRA344 * 0.10` | מס 10% על שכר דירה למגורים (`HACHDIRA222`) *([נספח ב׳](91-appendix-output-codes.md))* — בן/בת הזוג |
| 722 | `SW-TAB` + 22 | `MATAN-KNASOT-I` 8011 · [847](847-hishnif-shahar.md) | `HACHDIRA345 * 0.15` | מס 15% על שכר דירה בחו״ל (`HACHDIRA225`) *([נספח ב׳](91-appendix-output-codes.md))* — בן/בת הזוג |
| 723 | `SW-TAB` + 23 | `MATAN-KNASOT-I` 8016 · [847](847-hishnif-shahar.md) | `HACHHIMUR346 * 0.35` | מס 35% על הימורים והגרלות (`HACHHIMUR227`) *([נספח ב׳](91-appendix-output-codes.md))* — בן/בת הזוג |
| 724 | `SW-TAB` + 24 | `MATAN-KNASOT-I` 8021 · [847](847-hishnif-shahar.md) | `EZRA-RIB15-317 * 0.15` | מס 15% על ריבית (`EZRA-RIB15-078`) *([נספח ב׳](91-appendix-output-codes.md))* — בן/בת הזוג |
| 725 | `SW-TAB` + 25 | `MATAN-KNASOT-I` 8026 · [847](847-hishnif-shahar.md) | `EZRA-RIB10-316 * 0.10` | מס 10% על ריבית (`EZRA-RIB10-076`) *([נספח ב׳](91-appendix-output-codes.md))* — בן/בת הזוג |
| 726 | `SW-TAB` + 26 | `MATAN-KNASOT-I` 8031 · [847](847-hishnif-shahar.md) | `EZRA-RIB10-308 * 0.10` | מס 10% על ריבית (`EZRA-RIB10-074`) *([נספח ב׳](91-appendix-output-codes.md))* — בן/בת הזוג |
| 727 | `SW-TAB` + 27 | `MATAN-KNASOT-I` 8036 · [847](847-hishnif-shahar.md) | `HACMUG35-313 * 0.35` | מס 35% על `BHACHMUGBAL` (קוד 053) *([נספח ב׳](91-appendix-output-codes.md))* — בן/בת הזוג |
| 728 | `SW-TAB` + 28 | `MATAN-KNASOT-I` 8041 · [847](847-hishnif-shahar.md) | `EZRA-RIB20-326 * 0.20` | מס 20% על ריבית (`EZRA-RIB20-126`) *([נספח ב׳](91-appendix-output-codes.md))* — בן/בת הזוג |
| 729 | `SW-TAB` + 29 | `MATAN-KNASOT-I` 8046 · [847](847-hishnif-shahar.md) | `EZRA-RIB20-328 * 0.20` | מס 20% על ריבית (`EZRA-RIB20-067`) *([נספח ב׳](91-appendix-output-codes.md))* — בן/בת הזוג |
| 730 | שכבה 8 | `TABMAS-LHD` 13745 · [868](868-sikum-mas.md) | `MASTABB1 (8)` | **אין במילון** |
| 731 | שכבה 9 | `TABMAS-LHD` 13745 · [868](868-sikum-mas.md) | `MASTABB1 (9)` | **אין במילון** |
| 732 | שכבה 10 | `TABMAS-LHD` 13745 · [868](868-sikum-mas.md) | `MASTABB1 (10)` | **אין במילון** |
| 733 | שכבה 11 | `TABMAS-LHD` 13745 · [868](868-sikum-mas.md) | `MASTABB1 (11)` | **אין במילון** |
| 734 | שכבה 12 | `TABMAS-LHD` 13745 · [868](868-sikum-mas.md) | `MASTABB1 (12)` | **אין במילון** |
| 735 | שכבה 13 | `TABMAS-LHD` 13745 · [868](868-sikum-mas.md) | `MASTABB1 (13)` | **אין במילון** |
| 736 | שכבה 14 | `TABMAS-LHD` 13745 · [868](868-sikum-mas.md) | `MASTABB1 (14)` | **אין במילון** |
| 737 | שכבה 15 | `TABMAS-LHD` 13745 · [868](868-sikum-mas.md) | `MASTABB1 (15)` | **אין במילון** |
| 752 | `SW-TAB` + 52 | `MATAN-KNASOT-I` 8051 · [847](847-hishnif-shahar.md) | `EZRA-DIV25-341 * 0.25` | מס 25% על דיבידנד (`EZRA-DIV25-141`) *([נספח ב׳](91-appendix-output-codes.md))* — בן/בת הזוג |
| 753 | `SW-TAB` + 53 | `MATAN-KNASOT-I` 8056 · [847](847-hishnif-shahar.md) | `EZRA-DIV12-I231 * 0.12` | מס 12% על דיבידנד (`EZRA-DIV12-B231`) *([נספח ב׳](91-appendix-output-codes.md))* — בן/בת הזוג |
| 754 | `SW-TAB` + 54 | `MATAN-KNASOT-I` 8061 · [847](847-hishnif-shahar.md) | `EZRA-RIB25-357 * 0.25` | מס 25% על ריבית (`EZRA-RIB25-157`) *([נספח ב׳](91-appendix-output-codes.md))* — בן/בת הזוג |
| 755 | `SW-TAB` + 55 | `MATAN-KNASOT-I` 8066 · [847](847-hishnif-shahar.md) | `EZRA-DIV30-312 * 0.30` | מס 30% על דיבידנד (`EZRA-DIV30-055`) *([נספח ב׳](91-appendix-output-codes.md))* — בן/בת הזוג |
| 756 | `SW-TAB` + 56 | `MATAN-KNASOT-I` 8071 · [847](847-hishnif-shahar.md) | `EZRA-RIB25-342 * 0.25` | מס 25% על ריבית (`EZRA-RIB25-142`) *([נספח ב׳](91-appendix-output-codes.md))* — בן/בת הזוג |
| 757 | `SW-TAB` + 57 | `MATAN-KNASOT-I` 7951 · [847](847-hishnif-shahar.md) | `IYESEF` | מס יסף 3% (`BYESEF`) *([נספח ב׳](91-appendix-output-codes.md))* — בן/בת הזוג |
| 758 | `SW-TAB` + 58 | `MATAN-KNASOT-I` 8076 · [847](847-hishnif-shahar.md) | `EZRA-DIVMUADAF-325 * 0.20` | מס 20% על `EZRA-DIVMUADAF-173` *([נספח ב׳](91-appendix-output-codes.md))* — בן/בת הזוג |
| 759 | `SW-TAB` + 59 | `MATAN-KNASOT-I` 8082 · [847](847-hishnif-shahar.md) | `(EZRA-DIVZARA-336 * HEVMAS / 100)` | מס בשיעור `HEVMAS` (23%) על `EZRA-DIVZARA-174` *([נספח ב׳](91-appendix-output-codes.md))* — בן/בת הזוג |
| 760 | `SW-TAB` + 60 | `MATAN-KNASOT-I` 8087 · [847](847-hishnif-shahar.md) | `HACHPENSIA338 * 0.20` | מס 20% על `HACHPENSIA329` *([נספח ב׳](91-appendix-output-codes.md))* — בן/בת הזוג |
| 761 | `SW-TAB` + 61 | `MATAN-KNASOT-I` 8092 · [847](847-hishnif-shahar.md) | `ENRGIA347 * 0.31` | מס 31% על `ENRGIA335` (קוד 335) *([נספח ב׳](91-appendix-output-codes.md))* — בן/בת הזוג |
| 762 | `SW-TAB` + 62 | `MATAN-KNASOT-I` 8097 · [847](847-hishnif-shahar.md) | `EZRA-DIVMAHUTI-322 * 0.25` | מס 25% על `EZRA-DIVMAHUTI-320` *([נספח ב׳](91-appendix-output-codes.md))* — בן/בת הזוג |
| 763 | `SW-TAB` + 63 | `MATAN-KNASOT-I` 8102 · [847](847-hishnif-shahar.md) | `EZRA-HALUKA339 * 0.25` | מס 25% על `EZRA-HALUKA355` *([נספח ב׳](91-appendix-output-codes.md))* — בן/בת הזוג |
| 764 | `SW-TAB` + 64 | `MATAN-KNASOT-I` 8107 · [847](847-hishnif-shahar.md) | `EZRA-HALUKA340 * 0.30` | מס 30% על `EZRA-HALUKA356` *([נספח ב׳](91-appendix-output-codes.md))* — בן/בת הזוג |
| 765 | `SW-TAB` + 65 | `MATAN-KNASOT-I` 8112 · [847](847-hishnif-shahar.md) | `MILUIM-360 * 0.25` | מס 25% על `MILUIM-115` *([נספח ב׳](91-appendix-output-codes.md))* — בן/בת הזוג |
| 766 | `SW-TAB` + 66 | `MATAN-KNASOT-I` 8117 · [847](847-hishnif-shahar.md) | `EZRA-IHACH35-052 * 0.35` | מס 35% על `EZRA-BHACH35-050` *([נספח ב׳](91-appendix-output-codes.md))* — בן/בת הזוג |
| 812 | קבוע | `HISH-OVDAN-KOSHER` 14228 · [833](833-hish-ovdan-kosher.md) | `BKOSHER-HAF` | **אין במילון** |
| 821 | קבוע | `ZIKBACKWORK` 5610, `ZIKBACKWORK-1` 9017, `ZIKBACKWORK-2` 10838 · [844](844-zik-family.md), [847](847-hishnif-shahar.md), [848](848-hishmesh-shahar.md) | `AVODA-GV` | **אין במילון** |
| 825 | קבוע | `HISH-OVDAN-KOSHER` 14090, `HISH-KERENH` 14516 · [833](833-hish-ovdan-kosher.md), [834](834-hish-kerenh.md) | `SADE250` | **אין במילון** |
| 826 | קבוע | `HEM-HISH` 16024 · [838](838-hishuv-ptorim.md) | `SHMOR-126` | **אין במילון** |
| 827 | קבוע | `HEM-HISH` 16038 · [838](838-hishuv-ptorim.md) | `SHMOR-142` | **אין במילון** |
| 828 | קבוע | `HISH-OVDAN-KOSHER` 14187 · [833](833-hish-ovdan-kosher.md) | `SADE194` | **אין במילון** |
| 836 | קבוע | `HISH-ZIKB` 5647, `HISH-ZIKB-1` 9061, `HISH-ZIKB-M` 10881, `HISH-ZIKB-3` 12016 · [863](863-chishuv-zik-bgemel.md), [847](847-hishnif-shahar.md), [848](848-hishmesh-shahar.md), [850](850-huzhish.md) | `ZIK-45` | **אין במילון** |
| 837 | קבוע | `ZIKCX` 5684, `ZIKCX-1` 9101, `ZIKCX-2` 10921, `ZIKCX-3` 12053 · [844](844-zik-family.md), [847](847-hishnif-shahar.md), [850](850-huzhish.md) | `BZIKC-MOV` | **אין במילון** |
| 838 | קבוע | `ZIKCRET` 5691, `ZIKCRET-1` 9108, `ZIKCRET-2` 10927, `ZIKCRET-3` 12059 · [844](844-zik-family.md), [847](847-hishnif-shahar.md), [848](848-hishmesh-shahar.md), [850](850-huzhish.md) | `BZIKSP` | **אין במילון** |
| 844 | קבוע | `SIKBAS-SHA` 6887, `SIKBAS-SHASF-1` 9517, `HAFHETSF-3` 11454 · [846](846-matan-knasot.md), [847](847-hishnif-shahar.md), [848](848-hishmesh-shahar.md) | `MAS-KASPI` | **אין במילון** |
| 849 | קבוע | `HISH-OVDAN-KOSHER` 14120 · [833](833-hish-ovdan-kosher.md) | `SADE149` | **אין במילון** |
| 850 | קבוע | `HISH-OVDAN-KOSHER` 14060, `HISH-KERENH` 14509 · [833](833-hish-ovdan-kosher.md), [834](834-hish-kerenh.md) | `BESEK150` | **אין במילון** |
| 851 | קבוע | `HISH-OVDAN-KOSHER` 14134, `HISH-KERENH` 14530 · [833](833-hish-ovdan-kosher.md), [834](834-hish-kerenh.md) | `BCOR-ATZMAI` | **אין במילון** |
| 857 | קבוע | `HISH-OVDAN-KOSHER` 14075, `HISH-KERENH` 14537 · [833](833-hish-ovdan-kosher.md), [834](834-hish-kerenh.md) | `BCOR-IDUD` | **אין במילון** |
| 858 | קבוע | `HISH-OVDAN-KOSHER` 14157 · [833](833-hish-ovdan-kosher.md) | `BAV158` | **אין במילון** |
| 859 | קבוע | `HISH-OVDAN-KOSHER` 14202 · [833](833-hish-ovdan-kosher.md) | `BCOR-SHLITA` | **אין במילון** |
| 860 | קבוע | `EZ-RIKUZHON` 4655 · [832](832-ez-rikuzhon.md) | `PTOR-BEFOAL` | **אין במילון** |
| 861 | קבוע | `PTOR-MEUT-YECHOLET` 16122 · [838](838-hishuv-ptorim.md) | `PTOR-MEUT` | **אין במילון** |
| 862 | קבוע | `H-PTOR-GIL` 16145 · [838](838-hishuv-ptorim.md) | `PTOR-GIL` | **אין במילון** |
| 863 | קבוע | `H-PTOR-KIZVA` 16221 · [838](838-hishuv-ptorim.md) | `PTOR-KIZVA` | **אין במילון** |
| 868 | קבוע | `HISH-OVDAN-KOSHER` 14217 · [833](833-hish-ovdan-kosher.md) | `SADE068` | **אין במילון** |
| 876 | קבוע | `HEM-HISH` 16010 · [838](838-hishuv-ptorim.md) | `SHMOR-076` | **אין במילון** |
| 878 | קבוע | `HEM-HISH` 15996 · [838](838-hishuv-ptorim.md) | `SHMOR-078` | **אין במילון** |
| 881 | קבוע | `CHISHUV-ZIK-BTOAR` 13375 · [864](864-chishuv-zik-btoar.md) | `AVODA-GV` | **אין במילון** |
| 886 | קבוע | `ZIKCHOZER` 5225, `ZIKCHOZER-1` 8540, `ZIKCHOZER-2` 10333 · [844](844-zik-family.md), [847](847-hishnif-shahar.md), [848](848-hishmesh-shahar.md) | `BCHOZER` | **אין במילון** |
| 887 | קבוע | `HISH-ZIKB` 5652, `HISH-ZIKB-1` 9066, `HISH-ZIKB-M` 10886, `HISH-ZIKB-3` 12021 · [863](863-chishuv-zik-bgemel.md), [847](847-hishnif-shahar.md), [848](848-hishmesh-shahar.md), [850](850-huzhish.md) | `BZIK-NOSAF` | **אין במילון** |
| 888 | קבוע | `EZ-RIKUZHON` 4621 · [832](832-ez-rikuzhon.md) | `SACH-RAGIL-213-313` | **אין במילון** |
| 889 | קבוע | `HISH-OVDAN-KOSHER` 14105, `HISH-KERENH` 14523 · [833](833-hish-ovdan-kosher.md), [834](834-hish-kerenh.md) | `SADE200` | **אין במילון** |
| 913 | קבוע | `HISH-OVDAN-KOSHER` 14443 · [833](833-hish-ovdan-kosher.md) | `IKOSHER-HAF` | **אין במילון** |
| 916 | קבוע | `HEM-HISH` 16066 · [838](838-hishuv-ptorim.md) | `SHMOR-316` | **אין במילון** |
| 917 | קבוע | `HEM-HISH` 16052 · [838](838-hishuv-ptorim.md) | `SHMOR-317` | **אין במילון** |
| 922 | קבוע | `IZIKBACKWORK` 7757 · [847](847-hishnif-shahar.md) | `AVODA-GV` | **אין במילון** |
| 926 | קבוע | `HEM-HISH` 16080 · [838](838-hishuv-ptorim.md) | `SHMOR-326` | **אין במילון** |
| 927 | קבוע | `HISH-OVDAN-KOSHER` 14306, `HISH-KERENH` 14613 · [833](833-hish-ovdan-kosher.md), [834](834-hish-kerenh.md) | `SADE270` | **אין במילון** |
| 928 | קבוע | `HISH-OVDAN-KOSHER` 14402 · [833](833-hish-ovdan-kosher.md) | `SADE196` | **אין במילון** |
| 937 | קבוע | `ZIKCI` 7852 · [847](847-hishnif-shahar.md) | `IZIKC-MOV` | **אין במילון** |
| 942 | קבוע | `HEM-HISH` 16094 · [838](838-hishuv-ptorim.md) | `SHMOR-342` | **אין במילון** |
| 968 | קבוע | `HISH-OVDAN-KOSHER` 14432 · [833](833-hish-ovdan-kosher.md) | `SADE069` | **אין במילון** |
| 969 | קבוע | `HISH-OVDAN-KOSHER` 14335 · [833](833-hish-ovdan-kosher.md) | `SADE169` | **אין במילון** |
| 970 | קבוע | `HISH-OVDAN-KOSHER` 14275, `HISH-KERENH` 14606 · [833](833-hish-ovdan-kosher.md), [834](834-hish-kerenh.md) | `IESEK170` | **אין במילון** |
| 971 | קבוע | `HISH-OVDAN-KOSHER` 14350, `HISH-KERENH` 14627 · [833](833-hish-ovdan-kosher.md), [834](834-hish-kerenh.md) | `ICOR-ATZMAI` | **אין במילון** |
| 972 | קבוע | `HISH-OVDAN-KOSHER` 14372 · [833](833-hish-ovdan-kosher.md) | `IAV172` | **אין במילון** |
| 977 | קבוע | `HISH-OVDAN-KOSHER` 14291, `HISH-KERENH` 14634 · [833](833-hish-ovdan-kosher.md), [834](834-hish-kerenh.md) | `ICOR-IDUD` | **אין במילון** |
| 979 | קבוע | `HISH-OVDAN-KOSHER` 14417 · [833](833-hish-ovdan-kosher.md) | `ICOR-SHLITA` | **אין במילון** |
| 981 | קבוע | `HISH-IZIKB` 7807 · [863](863-chishuv-zik-bgemel.md) | `ZIK-45` | **אין במילון** |
| 982 | קבוע | `ZIKUIW` 7818 · [847](847-hishnif-shahar.md) | `IZIKSP` | **אין במילון** |
| 987 | קבוע | `HISH-IZIKB` 7812 · [863](863-chishuv-zik-bgemel.md) | `IZIK-NOSAF` | **אין במילון** |
| 988 | קבוע | `EZ-RIKUZHON` 4639 · [832](832-ez-rikuzhon.md) | `SACH-RAGIL-213-313` | **אין במילון** |
| 989 | קבוע | `HISH-OVDAN-KOSHER` 14321, `HISH-KERENH` 14620 · [833](833-hish-ovdan-kosher.md), [834](834-hish-kerenh.md) | `SADE300` | **אין במילון** |
| 992 | קבוע | `CHISHUV-ZIK-ITOAR` 13444 · [864](864-chishuv-zik-btoar.md) | `AVODA-GV` | **אין במילון** |
| 996 | קבוע | `ZIKCHOZERI` 7230, `ZIKCHOZERI-1` 10233 · [847](847-hishnif-shahar.md), [848](848-hishmesh-shahar.md) | `ICHOZER` | **אין במילון** |
| 997 | קבוע | `ZIKGARUSHI1` 7192, `ZIKIGARUSH1-1` 10195 · [847](847-hishnif-shahar.md), [848](848-hishmesh-shahar.md) | `EGARUSHI` | **אין במילון** |

## קודי קלט שמהודהדים ליומן

הקודים האלה נרשמים ליומן בדיוק כפי שהגיעו בקלט (קוד הפלט = קוד הקלט). מסומן ב־* — קוד שאינו במילון הרשמי.

**מטופס 1301 (189):** 004*, 005, 006, 008*, 009, 010*, 011, 012, 014, 018, 019, 022*, 024, 026*, 032, 037, 046, 048, 051, 066*, 073*, 077*, 096, 100*, 101, 102, 105, 106, 107, 108, 109, 111, 112, 113, 114, 116, 117, 118, 119, 120, 124, 125*, 130, 134*, 135, 136, 137, 138, 139, 140, 143, 144, 145*, 146*, 147*, 153*, 154*, 163, 164*, 176*, 177*, 180, 181, 182, 183, 184, 185, 186, 187, 188, 189, 190*, 195, 197*, 198*, 201, 202, 203*, 204, 205, 206, 207, 208, 210, 211, 212, 213, 214, 216, 217, 218, 219, 220, 223*, 224*, 226, 228, 229, 230*, 231*, 233, 234, 235, 236, 237, 238, 239, 240, 241, 242, 243, 244, 245, 248, 249, 251*, 252*, 253, 255*, 257, 258, 259, 260*, 262*, 263, 264*, 265*, 266*, 268, 269, 271, 272, 273, 274, 275, 276, 277, 278*, 280, 281*, 284, 285, 286, 287, 288, 289*, 290, 291*, 292, 294, 295, 296, 297, 298, 299, 306*, 307, 309, 318*, 319, 323, 324*, 327, 330*, 331, 332, 333*, 334*, 337, 343, 348*, 349*, 350, 351, 352*, 353*, 358, 359*, 361, 362, 363*, 364, 365, 366, 368*, 369, 370, 371*, 372

**מנתוני חו״ל (63):** 401*, 402*, 403*, 404*, 405*, 406*, 407*, 408*, 410*, 411*, 412*, 413*, 414*, 415*, 416*, 417*, 418*, 420*, 422*, 423*, 424*, 427*, 428*, 429*, 431*, 438*, 439*, 442*, 443*, 445*, 448*, 450*, 451*, 452*, 453*, 454*, 455*, 457*, 458*, 459*, 460*, 461*, 462*, 463*, 464*, 465*, 466*, 467*, 468*, 469*, 470*, 472*, 473*, 474*, 475*, 476*, 477*, 478*, 479*, 480*, 481*, 482*, 493*

## במילון — ולא נכתבים בשום דרך

קודים שבמילון הרשמי, שהתוכנית לא כותבת לא כקבוע, לא כבסיס + n, לא כשכבה ולא כהד. ייתכן שהם שייכים לשנים אחרות או למערכת אחרת שמשתמשת באותו מילון.

015, 016, 017, 023, 034, 040, 041, 042, 043, 044, 054, 056, 064, 070, 079, 088, 091, 097, 128, 131, 132, 148, 155, 160, 166, 179, 191, 199, 209, 222, 256, 279

---

*נוצר מ־SHSHAZ22-Karin.TXT ומ־91-appendix-output-codes.md*

<!-- nav:start -->

---

**הקודם:** [נספח ב׳ — מילון קודי פלט](91-appendix-output-codes.md) · [תוכן העניינים](../README.md#תוכן-העניינים)

<!-- nav:end -->
