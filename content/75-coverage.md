---
title: כיסוי התיעוד
level: רמה 3 · עיון
group: רמה 3
order: 75
---

# SHSHAZ22 — כיסוי התיעוד

> **מסמך זה נוצר אוטומטית** על ידי `tools/analyze.py` מתוך קוד המקור ומתוך דפי רמה 4. אין לערוך אותו ידנית. הריצו מחדש את הכלי אחרי שינוי בקוד **או** בתיבת "📍 מיקום בקוד" של דף ברמה 4, ואחר כך את `build.py`.

## איך נקבע הכיסוי

לכל תווית Paragraph בקוד המקור, הכלי בודק את תיבת "📍 מיקום בקוד" שבראש כל דף ברמה 4 (`8xx`):

1. **דף משלה** — שם הפסקה מופיע בתיבה ככתוב בקוד (למשל `MASROUT`). אם כמה דפים מזכירים אותה — הדף שבכותרתו היא מופיעה, ואם אין כזה, הדף שמזכיר אותה ראשונה בתיבה.
2. **בטווח של דף** — השורה הראשונה של הפסקה נמצאת בטווח שורות שהתיבה מצהירה עליו (כך מכוסים דפי המשפחות, למשל 324 ה־handlers ב־813).
3. **תווית יציאה** — `EX-…` שאף דף לא מצהיר עליה; אין בה לוגיקה.
4. **לא מכוסה** — כל השאר.

> **מגבלה:** "מכוסה" פירושו שדף לוקח אחריות על הפסקה — בשם או בטווח. זה **לא** אומר שכל שורה בה מוסברת. דפי משפחה מתארים את הדפוס, לא כל עותק.

## סיכום

| מצב | תוויות | חלק |
|---|---:|---:|
| דף משלה | 196 | 21.6% |
| בטווח של דף | 678 | 74.8% |
| תווית יציאה | 32 | 3.5% |
| **לא מכוסה** | **0** | 0.0% |
| **סך הכול** | **906** | 100% |

## לא מכוסה

אין — כל פסקת לוגיקה שייכת לדף ברמה 4.

## לפי שלב

| שלב | דפים | תוויות |
|---|---:|---:|
| 81x — טעינה | 5 | 399 |
| 82x — רווחי הון | 7 | 37 |
| 83x — הכנות | 9 | 33 |
| 84x — מנועי חישוב | 10 | 300 |
| 85x — סיום | 4 | 45 |
| 86x — שגרות עזר | 8 | 60 |

> **שם כפול:** `NIKMATARAI` (שורות 7066, 9833) — אותו שם לשתי פסקאות. זה עובד רק כי אף `PERFORM` או `GO TO` לא פונה אליו; פנייה כזו תהיה דו־משמעית.

## לפי דף

לכל דף: מספר התוויות שהוא מכסה, ושמותיהן (מודגש = בשם; רגיל = בטווח).

| דף | תוויות | שורות | פסקאות |
|---|---:|---|---|
| [811](811-klit-i1.md) KLIT-I1 — פתיחה: אתחול, כותרת השומה וגיל פרישה | 1 | 2621–2704 | **`KLIT-I1`** |
| [812](812-teinat-sade.md) TEINAT-SADE — לולאת טעינת השדות | 4 | 2705–2775 | **`TEINAT-SADE`**, **`AX`**, **`AX1`**, **`ERR`** |
| [813](813-rnnn-handlers.md) Rnnn — משפחת ה־handlers של טופס 1301 | 324 | 2808–3929 | **`R251`**, **`R252`**, ועוד 322 בטווח |
| [814](814-teina-chul.md) TEINA-CHUL — לולאת נספח חו״ל וה־handlers‏ Cnnn | 67 | 2776–4122 | **`TEINA-CHUL`**, **`CHUL`**, **`AX-CHUL`**, **`ERCH`**, **`C401`**, **`C493`**, ועוד 61 בטווח |
| [815](815-sof-teina.md) SOF-TEINA — סיום הטעינה ורישום נתוני המקור | 3 | 4131–14042 | **`SOF-TEINA`**, **`NETUNEY-MAKOR-LHD`**, **`EX-MAKOR-LHD`** |
| [820](820-azmai-gv.md) AZMAI-GV — מנהל שלב רווחי ההון | 3 | 4155–4289 | **`AZMAI-GV`**, **`EX-AZMAI-GV`**, **`HIPUS-HACH-LOKAVIL`** |
| [821](821-klitat-revahon.md) KLITAT-REVAHON — קליטת נספח רווח הון | 3 | 4290–4325 | **`KLITAT-REVAHON`**, **`EX-KLITAT-REVAHON`**, **`IPUS-PRISA`** |
| [822](822-misui-hon.md) MISUI-HON — מיסוי רווחי הון | 2 | 13756–13941 | **`MISUI-HON`**, **`HEM-MISUI-HON`** |
| [823](823-kizuz-hefsedim.md) RIKUZ / KIZUZ-HEFSEDIM-HON — ריכוז הפסדים וקיזוזם | 7 | 4344–4405 | **`RIKUZ-HEFSEDIM-HON`**, `EX-R-HEFSEDIM-HON`, **`KIZUZ-HEFSEDIM-HON`**, **`KIZUZ-REALI-25`**, **`KIZUZ-REALI-SHINUY`**, **`KIZUZ-INF`**, `EX-K-HEFSEDIM-HON` |
| [824](824-revah-aft-kizuzh.md) REVAH-AFT-KIZUZH — הרווח אחרי הקיזוז ודירת מגורים | 4 | 4193–4343 | **`REVAH-AFT-KIZUZH`**, `EX-REVAH-AFT-KIZUZH`, **`DIRAT-MEGORIM`**, `EX-DIRAT-MEGORIM` |
| [825](825-ahuz-memuza.md) BAHUZ / IAHUZ / MAHUZ-MEMUZA — ממוצע משוקלל של הפטור משבח | 6 | 4238–4283 | **`BAHUZ-MEMUZA`**, `EX-BAHUZ-MEMUZA`, **`IAHUZ-MEMUZA`**, `EX-IAHUZ-MEMUZA`, **`MAHUZ-MEMUZA`**, `EX-MAHUZ-MEMUZA` |
| [826](826-prisat-hon.md) PRISAT-HON — פריסת רווח הון ומס לפי שנים קודמות | 12 | 4311–4493 | **`KLITAT-PRISA`**, **`BDIKAT-PRISA`**, `EX-BDIKAT-PRISA`, **`PRISAT-HON`**, **`PRIS-1`**, **`PRIS-2`**, `EX-PRISAT-HON`, **`HISHUV-MAS-PRISA`**, **`HMP1`**, **`HMP2`**, **`SOF-HISHUV-BENAIM`**, `EX-HISHUV-MAS-PRISA` |
| [830](830-sikumhach-shahar.md) SIKUMHACH-SHAHAR + RIKUZREVAHON — כניסה לשלב ההכנות | 2 | 4494–4556 | **`SIKUMHACH-SHAHAR`**, **`RIKUZREVAHON`** |
| [831](831-sikum-revahon.md) SIKUM-REVAHON — ריכוז רווחי ההון לפי בן זוג ושיעור | 2 | 13476–13639 | **`SIKUM-REVAHON`**, `EX-SIKUM-REVAHON` |
| [832](832-ez-rikuzhon.md) EZ-RIKUZHON — הפעלת ההכנות וסכומי ההכנסה | 1 | 4557–4691 | **`EZ-RIKUZHON`** |
| [833](833-hish-ovdan-kosher.md) HISH-OVDAN-KOSHER — ניכוי ביטוח אובדן כושר עבודה | 2 | 14043–14475 | **`HACHANOT-HISHUV`**, **`HISH-OVDAN-KOSHER`** |
| [834](834-hish-kerenh.md) HISH-KERENH — ניכוי הפקדה לקרן השתלמות לעצמאי | 3 | 14476–15596 | **`HISH-KERENH`**, **`HAF-KEREN-HISH`**, `EX-HAF-KH` |
| [835](835-hem-hachanot.md) HEM-HACHANOT — ריכוז הכנסות ובחירת מסלול ההכנה | 3 | 14670–14801 | **`HEM-HACHANOT`**, **`NEXT-HACHANOT-HISHUV`**, **`EX-HACHANOT-HISHUV`** |
| [836](836-hachanot-maslulim.md) HACHANOT-YAHID / NIFRAD / MEUHAD — שלוש הכנות המסלול | 7 | 14802–15490 | **`HACHANOT-NIFRAD`**, **`NX-HACHANOT-NIFRAD`**, `EX-HACHANOT-NIFRAD`, **`HACHANOT-MEUHAD`**, `EX-HACHANOT-MEUHAD`, **`HACHANOT-YAHID`**, `EX-YAHID` |
| [837](837-hibur-rechush.md) HIBUR-RECHUSH / SHTILA / SIDUR-SIMUN — שגרות העברת הרכוש | 7 | 14881–15155 | **`HIBUR-RECHUSH-RASHUM`**, **`IPUS-RASHUM`**, **`HIBUR-RECHUSH-BENZUG`**, **`SHTILA-LMESHUTAF`**, **`EX-HIBUR-BENZUG`**, **`SIDUR-SIMUN-REVHON`**, **`HAFACHA-SIMUN-REVHON`** |
| [838](838-hishuv-ptorim.md) HISHUV-PTORIM — פטורים על ריבית מפקדונות | 6 | 15769–16223 | **`HISHUV-PTORIM`**, **`HEM-HISH`**, **`EX-HISHUV-PTORIM`**, **`PTOR-MEUT-YECHOLET`**, **`H-PTOR-GIL`**, **`H-PTOR-KIZVA`** |
| [840](840-ex-sikumhach.md) EX-SIKUMHACH — ניתוב למנוע החישוב | 1 | 4692–4717 | **`EX-SIKUMHACH`** |
| [841](841-hishyahid-shahar.md) HISHYAHID-SHAHAR — כניסה למנוע היחיד וניכויים | 8 | 4718–4789 | **`HISHYAHID-SHAHAR`**, **`GIVELEUMIB`**, **`GIVENIKOIL`**, **`GIVENIKFILM`**, **`NIKELSINTMOPB`**, `NIKELSINTMOPBSF`, **`NIKMATARAB`**, **`NIKYAHID-SHAHARSF`** |
| [842](842-bef-b-sha.md) BEF-B-SHA — שכבות ההכנסה וחישוב המס עליהן | 2 | 4790–5004 | **`BEF-B-SHA`**, **`BEFMAS-SHA-BSF`** |
| [843](843-masrout.md) MASROUT — מס לפי מדרגות לכל קומת הכנסה | 25 | 13640–13734 | **`MASROUT`**, **`HEMRUTM`**, `MASROUT1`, **`LOOPMAS`**, **`KADEMING`**, **`FINDMAS`**, **`MISUI`**, `PMBUILT12`, `MASROUT81`, `MASMISUI28`, `MISUI2`, **`MASFMIG`**, `MASFMIGX`, `MASF1`, `MASF1X`, `MASFMIG1`, `MASFMIG1X`, `PMBUILT3`, `MASROUT83`, `MASROUT83X`, `MASROUT83Y`, `LOOPMASA`, `ENDMISUI`, `ENDMIS1`, **`MASROUTSF`** |
| [844](844-zik-family.md) ZIK… — משפחת שגרות הזיכוי במנוע היחיד | 42 | 5005–10923 | **`ZIKALMAN`**, **`ZIKTRUM143`**, **`NEXT-HISHHUZ`**, **`ZIKGARUSHI-1`**, **`ZIKCX-2`**, ועוד 37 בטווח |
| [845](845-hishuv-hanacha.md) HISHUV-HANACHA / HAN-GIL60 — המדרגות הנמוכות כהנחה | 27 | 5714–6541 | **`BEFMAS-SHA-B`**, **`BEFHEMSHECH`**, **`BEFHEMSHECH-SOF`**, **`HISHUV-HANACHA`**, `EX-HISHUV-HANACHA`, **`HAN-GIL60`**, `HEMM`, `HEM-60`, `EX-HAN-GIL60`, **`HAN-GIL60P`**, `HEM-60P`, `EX-HAN-GIL60P`, **`HAN-GIL601`**, `HEM-601`, `EX-HAN-GIL601`, **`HAN-GIL60A`**, `HEM-60A`, `EX-HAN-GIL60A`, **`HAN-GIL60AP`**, `HEM-60AP`, `EX-HAN-GIL60AP`, **`HAN-GIL60B`**, `EX-HAN-GIL60B`, **`HAN-GIL60BP`**, `EX-HAN-GIL60BP`, **`HAN-GIL60C`**, `EX-HAN-GIL60C` |
| [846](846-matan-knasot.md) MATAN-KNASOT / HAFHET / SIKBAS-SHA — סיום מנוע היחיד | 6 | 6542–7005 | **`MATAN-KNASOT`**, **`HAFHET`**, **`NEXTMAS`**, **`LASTMAS`**, **`HAFHETSF`**, **`SIKBAS-SHA`** |
| [847](847-hishnif-shahar.md) HISHNIF-SHAHAR — המנוע הנפרד (שני מעברים) | 115 | 7006–9659 | **`HISHNIF-SHAHAR`**, **`NIKWIFE-SHA`**, **`SIKBAS-SHA-2`**, **`HISHNIF-BAAL`**, **`SIKBAS-SHASF-1`**, ועוד 110 בטווח |
| [848](848-hishmesh-shahar.md) HISHMESH-SHAHAR — המנוע המאוחד | 74 | 9660–11613 | **`HISHMESH-SHAHAR`**, **`ZIKM-38B`**, **`HISHM-38B`**, **`HAFHET-3`**, ועוד 70 בטווח |
| [849](849-hashvaa.md) ההשוואה נפרד / מאוחד — איזו שומה נשמרת | 0 | — | אין תוויות משלו — הדף מתאר קטע בתוך פסקה של דף אחר |
| [850](850-huzhish.md) HUZHISH — מנוע תושב החוץ | 22 | 11614–12069 | **`HUZHISH`**, `GIVENIKOIL-3`, `GIVENIKFILM-3`, `NIKELSINTMOPB-3`, `NIKELSINTMOPBSF-3`, `NIKMATARAB-3`, **`NIKHUZSF`**, **`HUZHISH-SHAHAR-HEM`**, **`ZIKUIHUZ`**, `ZIKOVEDET-NES3`, `ZIKOVEDET-NESSF3`, `ZIKTOSHEZOR-3`, `ZIKTOSHEZOR-3-SF`, `ZIKTOSHAVHUZ-3`, `ZIKTOSHAVHUZ-3-SF`, `BZIKMISHMAROT-3`, `HISH-ZIKB-3`, `ZIKCX-3`, `ZIKCXSF-3`, `ZIKCRET-3`, `ZIKTRUM143-3`, **`ZIKUIHUZSF`** |
| [851](851-hishuv-zikchul.md) HISHUV-ZIKCHUL — זיכוי בגין מס ששולם בחו״ל | 17 | 16843–17662 | **`HISHUV-ZIKCHUL`**, `EX-HISHUV-ZIKCHUL`, **`HISHUV-TIKRA-RAGIL`**, **`HISHUV-CHUL-YESEF`**, **`HISHUV-MAS-LCHUL`**, **`HAFCHUL`**, **`NEXTCHUL`**, **`LASTCHUL`**, **`HAFCHULSF`**, **`TIKUN-ITROT-MEYUCHADIM`**, **`TIKUN-ITROT-REGILIM`**, **`HISHUV-TIKRA-BFOAL`**, **`TIKUN-TELEM-HON-CHUL`**, **`SACH-MAS-REVHON-TELEM`**, **`TIKUN-TELEM-HON-CHUL-RAGIL`**, **`SHMIRAT-ITROT-MEYUCHADIM`**, **`SHMIRAT-ITROT-REGILIM`** |
| [852](852-hacol.md) HACOL — בסיס המקדמות והכנת הפלט | 1 | 12070–12190 | **`HACOL`** |
| [853](853-ktiva.md) KTIVA — כתיבת הפלט וסוף התוכנית (ו־LINK-SHNSHUMA שלא רצה) | 5 | 12191–17763 | **`KTIVA`**, **`SHTILAT-ISKOT-HON`**, `EX-SHTILAT-ISKOT`, **`LINK-SHNSHUMA`**, `EX-LINK-SHNSHUMA` |
| [861](861-hach-lhd.md) HACH-LHD — שמירת שורה בשומה | 1 | 4123–4126 | **`HACH-LHD`** |
| [862](862-gemyahid.md) GEMYAHID / GEMNIFW — ניכוי גמל ופנסיה | 19 | 12236–12699 | **`GEMYAHID`**, **`GEMYAHIDX`**, **`GEMYAHIDSF`**, **`GEMYAHID73`**, **`HEMGEM1`**, **`HEMGEM2`**, **`HEMGEM3`**, **`HEMGEM4`**, **`HISHUV4AHUZ`**, **`GEMNIFW73`**, **`HEMGEMW1`**, `HEMGEMW2`, **`HEMGEMW3`**, `HISHUV4AHUZW`, **`GEMNIFW`**, **`GEMNIFWX`**, **`GEMNIFWSF`**, **`BGEM-TIKUN152`**, **`IGEM-TIKUN152`** |
| [863](863-chishuv-zik-bgemel.md) CHISHUV-ZIK-BGEMEL / -IGEMEL — זיכוי על הפקדות לקצבה וביטוח | 8 | 5642–13312 | **`HISH-ZIKB`**, **`HISH-IZIKB`**, **`CHISHUV-ZIK-BGEMEL`**, **`BZIKB-NEXT`**, `EX-CHISHUV-ZIK-BGEMEL`, **`CHISHUV-ZIK-IGEMEL`**, `IZIKB-NEXT`, `EX-CHISHUV-ZIK-IGEMEL` |
| [864](864-chishuv-zik-btoar.md) CHISHUV-ZIK-BTOAR / -ITOAR — זיכוי על תואר אקדמי | 4 | 13313–13449 | **`CHISHUV-ZIK-BTOAR`**, `EX-CHISHUV-ZIK-BTOAR`, **`CHISHUV-ZIK-ITOAR`**, `EX-CHISHUV-ZIK-ITOAR` |
| [865](865-nek-yeled-2012.md) HISHUV-NEK-YELED-…-2012 — נקודות זיכוי לילדים לפי גיל | 4 | 7546–17848 | **`ZIKYELADIMI`**, **`HISHUV-NEK-YELED-MISH-2012`**, **`HISHUV-NEK-YELED-YAHID-2012`**, **`HISHUV-NEK-YELED-NIFRD-2012`** |
| [866](866-bhoradat-nik.md) BHORADAT-NIK / IHORADAT-NIK — מי סופג את הניכויים | 9 | 16225–16840 | **`BHORADAT-NIK`**, `EX-BHORADAT-NIK`, **`IHORADAT-NIK`**, `EX-IHORADAT-NIK`, **`HORADA-REVHON-15`**, **`HORADA-REVHON-20`**, **`HORADA-REVHON-25`**, **`HORADA-REVHON-30`**, **`HORADA-REVHON-35`** |
| [867](867-hach-lhd-rechush.md) HACH-LHD-RECHUSH / HACH-LHD-CHUL — רישום רכוש וחו״ל ביומן | 3 | 4127–15433 | **`HACH-LHD-CHUL`**, **`HACH-LHD-RECHUSH`**, `EX-HACH-LHD-RECHUSH` |
| [868](868-sikum-mas.md) שגרות הסיכום — SICUM-MAS, SIKUMMAS, MASHON-TELEM ועוד | 12 | 13735–17719 | **`IPUS-TABMAS`**, **`TABMAS-LHD`**, **`SICUM-MAS`**, **`MAS-REGILIM`**, **`SIKUMMAS`**, **`SIKUMMASSF`**, **`MASHON-TELEM`**, **`SOF-MASHON`**, **`SIKUM-IZIK-PRISA`**, **`SIKUM-BZIK-PRISA`**, **`BTIPUL-053-ZIK`**, **`ITIPUL-053-ZIK`** |

## תוויות יציאה (32)

`EX-BGEM-TIKUN152`, `EX-IGEM-TIKUN152`, `EX-TABMAS-LHD`, `EX-MISUI-HON`, `EX-SICUM-MAS`, `EX-MAS-REGILIM`, `EX-SIKUM-IZIK-PRISA`, `EX-SIKUM-BZIK-PRISA`, `EX-PTOR-MEUT-YECHOLET`, `EX-H-PTOR-GIL`, `EX-H-PTOR-KIZVA`, `EX-HORADA-REVHON-15`, `EX-HORADA-REVHON-20`, `EX-HORADA-REVHON-25`, `EX-HORADA-REVHON-30`, `EX-HORADA-REVHON-35`, `EX-HISHUV-TIKRA-RAGIL`, `EX-HISHUV-CHUL-YESEF`, `EX-HISHUV-MAS-LCHUL`, `EX-TIKUN-ITROT-MEYUCHADIM`, `EX-TIKUN-ITROT-REGILIM`, `EX-HISHUV-TIKRA-BFOAL`, `EX-TIKUN-TELEM-HON-CHUL`, `EX-SACH-MAS-REVHON-TELEM`, `EX-TIKUN-TELEM-HON-CHUL-RAGIL`, `EX-SHMIRAT-ITROT-MEYUCHADIM`, `EX-SHMIRAT-ITROT-REGILIM`, `EX-BTIPUL-053-ZIK`, `EX-ITIPUL-053-ZIK`, `EX-HISHUV-NEK-YELED-MISH-2012`, `EX-HISHUV-NEK-YELED-YAHID-2012`, `EX-HISHUV-NEK-YELED-NIFRD-2012`

---

*נוצר מ־SHSHAZ22-Karin.TXT*

<!-- nav:start -->

---

**הקודם:** [מילון מבני נתונים](74-data-structures.md) · [תוכן העניינים](../README.md#תוכן-העניינים) · **הבא:** [KLIT-I1 — פתיחה: אתחול, כותרת השומה וגיל פרישה](811-klit-i1.md)

<!-- nav:end -->
