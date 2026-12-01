# תיעוד SHSHAZ22 — פרויקט האתר

אתר סטטי בעברית המתעד את תוכנית ה־COBOL לחישוב שומת מס ליחיד (2022).
כל המסמכים נבנים אוטומטית מקובצי Markdown — **אין צורך לערוך שום קובץ ניהול/רשימה**.

> **בקצרה — איך מריצים:** מתיקיית הפרויקט:
> ```
> python tools/analyze.py
> python build.py
> ```
> ואז פותחים את `site/index.html` בדפדפן (לחיצה כפולה). הכול עובד בלי אינטרנט.
> ההסבר המלא — ב"[הרצה ובניית האתר](#הרצה-ובניית-האתר-markdown--html)" שאחרי תוכן העניינים.

<!-- contents:start -->
## תוכן העניינים

> נוצר אוטומטית בכל הרצה של `python build.py` — לא לערוך ידנית. לאתר ה־HTML: `site/index.html`.

**התחלה**

- [מדריך התחלה](content/05-start-here.md)

**רמה 1**

- [מבט־על](content/10-overview.md)

**יסודות**

- [COBOL למפתח/ת המודרני/ת](content/15-cobol-primer.md)
- [מעקב מספרי — דוגמה מקצה לקצה](content/16-worked-trace.md)
- [תרשימי זרימה](content/17-diagrams.md)

**רמה 2**

- [טעינת נתונים](content/21-data-loading.md)
- [רווחי הון](content/22-capital-gains.md)
- [הכנות לחישוב](content/23-preparation.md)
- [מנוע החישוב ליחיד](content/24-individual-engine.md)
- [חישוב נפרד ומאוחד](content/25-separate-joint-engines.md)
- [תושב חוץ ושלב הסיום](content/26-foreign-finalisation.md)

**רמה 3**

- [תרשים קריאות](content/70-call-graph.md)
- [אינדקס פסקאות](content/71-paragraph-index.md)
- [אינדקס שדות (ניתוח השפעה)](content/72-field-index.md)
- [מדריך שינוי — פסקאות קריטיות](content/73-change-guide.md)
- [מילון מבני נתונים](content/74-data-structures.md)
- [כיסוי התיעוד](content/75-coverage.md)
- [ממצאים — מה נראה שגוי, מת או מפתיע](content/76-findings.md)

**רמה 4 — פסקאות**

- [KLIT-I1 — פתיחה: אתחול, כותרת השומה וגיל פרישה](content/811-klit-i1.md)
- [TEINAT-SADE — לולאת טעינת השדות](content/812-teinat-sade.md)
- [Rnnn — משפחת ה־handlers של טופס 1301](content/813-rnnn-handlers.md)
- [TEINA-CHUL — לולאת נספח חו״ל וה־handlers‏ Cnnn](content/814-teina-chul.md)
- [SOF-TEINA — סיום הטעינה ורישום נתוני המקור](content/815-sof-teina.md)
- [AZMAI-GV — מנהל שלב רווחי ההון](content/820-azmai-gv.md)
- [KLITAT-REVAHON — קליטת נספח רווח הון](content/821-klitat-revahon.md)
- [MISUI-HON — מיסוי רווחי הון](content/822-misui-hon.md)
- [RIKUZ / KIZUZ-HEFSEDIM-HON — ריכוז הפסדים וקיזוזם](content/823-kizuz-hefsedim.md)
- [REVAH-AFT-KIZUZH — הרווח אחרי הקיזוז ודירת מגורים](content/824-revah-aft-kizuzh.md)
- [BAHUZ / IAHUZ / MAHUZ-MEMUZA — ממוצע משוקלל של הפטור משבח](content/825-ahuz-memuza.md)
- [PRISAT-HON — פריסת רווח הון ומס לפי שנים קודמות](content/826-prisat-hon.md)
- [SIKUMHACH-SHAHAR + RIKUZREVAHON — כניסה לשלב ההכנות](content/830-sikumhach-shahar.md)
- [SIKUM-REVAHON — ריכוז רווחי ההון לפי בן זוג ושיעור](content/831-sikum-revahon.md)
- [EZ-RIKUZHON — הפעלת ההכנות וסכומי ההכנסה](content/832-ez-rikuzhon.md)
- [HISH-OVDAN-KOSHER — ניכוי ביטוח אובדן כושר עבודה](content/833-hish-ovdan-kosher.md)
- [HISH-KERENH — ניכוי הפקדה לקרן השתלמות לעצמאי](content/834-hish-kerenh.md)
- [HEM-HACHANOT — ריכוז הכנסות ובחירת מסלול ההכנה](content/835-hem-hachanot.md)
- [HACHANOT-YAHID / NIFRAD / MEUHAD — שלוש הכנות המסלול](content/836-hachanot-maslulim.md)
- [HIBUR-RECHUSH / SHTILA / SIDUR-SIMUN — שגרות העברת הרכוש](content/837-hibur-rechush.md)
- [HISHUV-PTORIM — פטורים על ריבית מפקדונות](content/838-hishuv-ptorim.md)
- [EX-SIKUMHACH — ניתוב למנוע החישוב](content/840-ex-sikumhach.md)
- [HISHYAHID-SHAHAR — כניסה למנוע היחיד וניכויים](content/841-hishyahid-shahar.md)
- [BEF-B-SHA — שכבות ההכנסה וחישוב המס עליהן](content/842-bef-b-sha.md)
- [MASROUT — מס לפי מדרגות לכל קומת הכנסה](content/843-masrout.md)
- [ZIK… — משפחת שגרות הזיכוי במנוע היחיד](content/844-zik-family.md)
- [HISHUV-HANACHA / HAN-GIL60 — המדרגות הנמוכות כהנחה](content/845-hishuv-hanacha.md)
- [MATAN-KNASOT / HAFHET / SIKBAS-SHA — סיום מנוע היחיד](content/846-matan-knasot.md)
- [HISHNIF-SHAHAR — המנוע הנפרד (שני מעברים)](content/847-hishnif-shahar.md)
- [HISHMESH-SHAHAR — המנוע המאוחד](content/848-hishmesh-shahar.md)
- [ההשוואה נפרד / מאוחד — איזו שומה נשמרת](content/849-hashvaa.md)
- [HUZHISH — מנוע תושב החוץ](content/850-huzhish.md)
- [HISHUV-ZIKCHUL — זיכוי בגין מס ששולם בחו״ל](content/851-hishuv-zikchul.md)
- [HACOL — בסיס המקדמות והכנת הפלט](content/852-hacol.md)
- [KTIVA — כתיבת הפלט וסוף התוכנית (ו־LINK-SHNSHUMA שלא רצה)](content/853-ktiva.md)
- [HACH-LHD — שמירת שורה בשומה](content/861-hach-lhd.md)
- [GEMYAHID / GEMNIFW — ניכוי גמל ופנסיה](content/862-gemyahid.md)
- [CHISHUV-ZIK-BGEMEL / -IGEMEL — זיכוי על הפקדות לקצבה וביטוח](content/863-chishuv-zik-bgemel.md)
- [CHISHUV-ZIK-BTOAR / -ITOAR — זיכוי על תואר אקדמי](content/864-chishuv-zik-btoar.md)
- [HISHUV-NEK-YELED-…-2012 — נקודות זיכוי לילדים לפי גיל](content/865-nek-yeled-2012.md)
- [BHORADAT-NIK / IHORADAT-NIK — מי סופג את הניכויים](content/866-bhoradat-nik.md)
- [HACH-LHD-RECHUSH / HACH-LHD-CHUL — רישום רכוש וחו״ל ביומן](content/867-hach-lhd-rechush.md)
- [שגרות הסיכום — SICUM-MAS, SIKUMMAS, MASHON-TELEM ועוד](content/868-sikum-mas.md)

**נספחים**

- [נספח א׳ — מילון קודי שדות](content/90-appendix-field-codes.md)
- [נספח ב׳ — מילון קודי פלט](content/91-appendix-output-codes.md)
- [קודי פלט — מתוך הקוד](content/92-output-codes-from-code.md)

<!-- contents:end -->

## הרצה ובניית האתר (Markdown ← HTML)

### מה צריך
- **Python 3** (הפרויקט פותח ונבדק על Python 3.13).
- שתי ספריות: `mistune` ו־`beautifulsoup4` (הרשימה ב־`requirements.txt`). אין תלויות אחרות — לא Node, לא שרת, לא אינטרנט.

### התקנה חד־פעמית
במחשב עם גישה לאינטרנט:
```
pip install -r requirements.txt
```

**בסביבה מנותקת (air-gapped):** מורידים את החבילות במחשב מחובר, מעבירים את התיקייה, ומתקינים ממנה:
```
# במחשב המחובר (אותה גרסת Python ואותה מערכת הפעלה כמו בסביבה המנותקת):
pip download -r requirements.txt -d wheels

# בסביבה המנותקת, אחרי העברת התיקייה wheels:
pip install --no-index --find-links wheels -r requirements.txt
```
שלוש החבילות שיורדות (`mistune`, `beautifulsoup4`, `soupsieve`) הן Python טהור, כך שהן מתאימות לכל מערכת הפעלה.
בדיקה שההתקנה הצליחה: `python -c "import mistune, bs4; print('ok')"`.

### הרצה
מתיקיית הפרויקט (`C:\code\cobol_framework`):
```
python tools/analyze.py
python build.py
```
1. **`tools/analyze.py`** קורא את קוד המקור (`source/SHSHAZ22-Karin.TXT`) ומייצר מחדש את המסמכים שנוצרים מהקוד:
   70, 71, 72, 75 ו־92 (ראו "[רענון המסמכים שנוצרים מהקוד](#רענון-המסמכים-שנוצרים-מהקוד)"). צריך אותו רק אחרי שינוי בקוד המקור
   או בנספח ב׳ — אבל אין נזק בהרצה בכל פעם.
2. **`build.py`** בונה את האתר: כל קובץ `content/*.md` הופך לעמוד `site/<slug>.html`, ובנוסף נוצרים
   `site/index.html` (דף הבית), `site/search-index.js` (אינדקס החיפוש) ו־`site/assets/` (עיצוב, סקריפט ו־Mermaid).
   אותה הרצה גם מעדכנת את הקישורים ואת "הקודם / הבא" בקובצי ה־`.md`, ואת תוכן העניינים בראש הקובץ הזה.

הריצו **תמיד** את `build.py` אחרון. הרצה שנייה שלו לא משנה דבר — כך יודעים שהכול עקבי.
את `site/` לא עורכים: הוא נבנה מחדש בכל הרצה.

### צפייה
פתחו את **`site/index.html`** בדפדפן — לחיצה כפולה מספיקה, אין צורך בשרת. הניווט, החיפוש, תרשימי Mermaid,
מצב כהה והדפסה עובדים כולם גם כשהקובץ נפתח ישירות מהדיסק.

### סביבה מנותקת — מה נטען מבחוץ?
**שום דבר.** האתר לא פונה לאינטרנט בכלל:
- אין CDN — `mermaid.min.js`, `app.js` ו־`style.css` מועתקים מ־`assets/` לתוך `site/assets/`.
- אין גופנים מבחוץ — הגופנים הם של המחשב (Arial, Segoe UI, Consolas).
- אין קישורים חיצוניים בתוכן — כל הקישורים הם בין עמודי האתר.
- אינדקס החיפוש הוא קובץ סקריפט מקומי (`search-index.js`), ולכן החיפוש עובד גם בלי שרת.

ב־`mermaid.min.js` מופיעות כתובות כמו `http://www.w3.org/2000/svg`, אבל אלה שמות מרחבי XML בתוך הקוד — הדפדפן לא פונה אליהן.

## איך נקבעים הסדר, הכותרת והקיבוץ
הבנייה מזהה כל קובץ לבד. אין manifest. הפרטים נלקחים מ:

**א. Front-matter בראש הקובץ (מומלץ):**
```
---
title: מנוע החישוב ליחיד
level: רמה 2 · חלק 4
group: רמה 2
order: 24
---
```
- `title` — הכותרת בתפריט ובעמוד.
- `level` — תת־כותרת (למשל "רמה 2 · חלק 4").
- `group` — הקיבוץ בתפריט (למשל "רמה 1", "רמה 2", "נספחים"). סדר הקבוצות נקבע ב־`groupOrder` שב־`config.json`;
  קבוצה שאינה ברשימה מוצגת אחריהן.
- `order` — מספר מיון (אופציונלי; גובר על מספר שם הקובץ).

**ב. ברירת מחדל משם הקובץ (אם אין front-matter):**
```
24-individual-engine.md   →   order = 24, slug = "individual-engine"
```
והכותרת נלקחת מכותרת ה־# הראשונה בקובץ.

> כלל אצבע: **המספר בתחילת שם הקובץ = מיקום המסמך בסדר.**
> רוצים להכניס מסמך בין 24 ל־25? קִראו לו `24b-...` או תנו `order` ביניים.

## תכונות האתר
- ניווט מקובץ לפי `group`.
- **חיפוש חופשי בטקסט** בכל המסמכים (עובד גם בפתיחה ישירה מהדיסק).
- **מצב תצוגה כהה** (נשמר בדפדפן).
- **כותרות מקור** על גושי קוד — כאשר בשורה שלפני גוש הקוד יש `` `📄 …` ``.
- **קישורי הצלבה** אוטומטיים ("חלק N", "חלק N §M", "נספח א׳", ושמות מסמכים) — ראו למטה.
- תוכן עניינים עם מעקב גלילה, הדפסה / PDF נקייה, והעתקת קישור.

## קישורים בקובצי ה־Markdown (קריאה ב־VS Code)
חלק מהקוראים קוראים את קובצי ה־`.md` ישירות ב־VS Code ולא את האתר. לכן כל הרצה של `python build.py`
כותבת קישורים אמיתיים **לתוך קובצי ה־`.md`** — אותם קישורים עובדים גם ב־VS Code וגם באתר:

- **הפניות** בטקסט הופכות לקישורים: `חלק 2` ← `[חלק 2](22-capital-gains.md)`;
  `חלק 4 §5` ← קישור ישר לסעיף 5 במסמך; `נספח א׳` / `נספח ב׳`; ושמות מסמכים מתוך `linkAliases`
  שב־`config.json` (למשל "אינדקס שדות"). קוד, כותרות, תרשימי Mermaid וקישורים קיימים אינם נוגעים.
- **"הקודם / הבא"** בסוף כל מסמך, וקישור ל**תוכן העניינים** שבראש `README.md`.
  הבלוק נמצא בין הסימונים `nav:start` / `nav:end` ונכתב מחדש בכל בנייה — **לא לערוך ידנית**.
  באתר הוא מוסתר (לאתר יש סרגל "הקודם / הבא" משלו).
- **תוכן העניינים** בראש `README.md` (בין הסימונים `contents:start` / `contents:end`) נכתב מחדש בכל בנייה.
- **עוגנים לסעיפים** נוצרים באותו כלל כמו ב־VS Code וב־GitHub, כך ש־`file.md#סעיף` עובד בשני המקומות.

טיפים ל־VS Code: פתחו תצוגה מקדימה עם `Ctrl+Shift+V` (או `Ctrl+K V` לצד הקוד) ולחצו על הקישורים.
תרשימי Mermaid מוצגים בתצוגה המקדימה רק עם התוסף **Markdown Preview Mermaid Support**.

> כותבים מסמך חדש? אין צורך לכתוב את הקישורים ידנית — מספיק לכתוב "חלק 2" או "נספח א׳"
> ולהריץ `python build.py`. כדי להוסיף שם מסמך חדש שיקושר אוטומטית, הוסיפו אותו ל־`linkAliases`.

## שליחה לעמיתים
לצפייה בלבד מספיק להעביר את תיקיית **`site/`** כולה (כולל `assets/` ו־`search-index.js`) ולפתוח את `site/index.html`.
לא צריך Python, שרת או אינטרנט.

## מבנה הפרויקט
```
content/     מקורות Markdown  ← כאן מוסיפים קבצים (מקור האמת)
assets/      style.css, app.js, mermaid.min.js (מקומי — אין CDN)
site/        פלט שנבנה (נדרס בכל בנייה — לא לערוך ידנית): עמודי HTML, search-index.js, assets/
config.json  שם האתר, סדר הקבוצות (groupOrder) ושמות מסמכים לקישור (linkAliases)
build.py     סקריפט הבנייה (זיהוי אוטומטי, קישורים ב־.md, האתר)
tools/       analyze.py — מחולל המסמכים שנוצרים מהקוד (70, 71, 72, 75, 92)
source/      קוד המקור של התוכנית (SHSHAZ22-Karin.TXT)
PROJECT-CONTEXT.md  תדריך להמשך העבודה עם Claude (החלטות, שיטה, מצב)
```

## רענון המסמכים שנוצרים מהקוד
חמישה מסמכים **נוצרים אוטומטית** מקוד המקור, כדי שלא יתיישנו:

| קובץ | מה הוא |
|---|---|
| `70-call-graph.md` | תרשים קריאות |
| `71-paragraph-index.md` | אינדקס פסקאות |
| `72-field-index.md` | אינדקס שדות (ניתוח השפעה) |
| `75-coverage.md` | כיסוי התיעוד — איזה דף מסביר כל פסקה |
| `92-output-codes-from-code.md` | קודי פלט — מה התוכנית כותבת ליומן, איפה, ואיזה סכום |

לרענון לאחר שינוי בקוד (או בנספח ב׳, או בתיבות המיקום של דפי רמה 4):
```
python tools/analyze.py
python build.py
```
המקור נקרא מ־`source/SHSHAZ22-Karin.TXT`. אפשר גם לתת נתיב אחר: `python tools/analyze.py path/to/SHSHAZ22-Karin.TXT`.
אל תערכו את חמשת הקבצים ידנית. הריצו תמיד `python build.py` **אחריו** — הוא מחזיר להם את הקישורים ואת "הקודם / הבא".

**אזהרות:** אם הטבלה "קודי הנמקה מחושבים" בנספח ב׳ כבר לא תואמת לקוד, `analyze.py` מדפיס שורות שמתחילות ב־`! 91:`.
תקנו את נספח ב׳ (ידני) והריצו שוב.

הפלט יציב: שתי הרצות על אותו קוד נותנות קבצים זהים, כך ש־git מראה רק שינויים אמיתיים.
