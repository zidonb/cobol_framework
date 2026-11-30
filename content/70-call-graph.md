---
title: תרשים קריאות
level: רמה 3 · מבנה
group: רמה 3
order: 70
---

# SHSHAZ22 — תרשים קריאות

> **מסמך זה נוצר אוטומטית** על ידי `tools/analyze.py` מתוך קוד המקור. אין לערוך אותו ידנית — הריצו מחדש את הכלי לאחר שינוי בקוד כדי לרענן אותו.

## תמונת מבנה

התוכנית מכילה **906 תוויות Paragraph**, מהן:

- **446** פסקאות לוגיקה (הזרימה המהותית),
- **387** handlers של שדות (`Rnnn`/`Cnnn`, נכנסים דרך `GO TO` מחושב — ראו [חלק 1](21-data-loading.md) ו[נספח א׳](90-appendix-field-codes.md)),
- **73** תוויות יציאה (`EX-…`).

## רוטינות בשימוש חוזר (הכי־נקראות)

פסקאות אלו נקראות מכל רחבי התוכנית; שינוי בהן משפיע רחב.

| Paragraph | מס׳ קריאות | שורות | תפקיד קצר |
|---|---|---|---|
| `HACH-LHD` | 189 | 4123–4126 | הוספת שורה ליומן הפלט |
| `HACH-LHD-CHUL` | 63 | 4127–4130 | שורת פלט לחו״ל |
| `HISHUV-CHUL-YESEF` | 18 | 17321–17340 | מס יסף על זיכוי חו״ל |
| `HISHUV-TIKRA-RAGIL` | 8 | 17301–17317 |  |
| `HISHUV-TIKRA-BFOAL` | 7 | 17518–17523 |  |
| `SIDUR-SIMUN-REVHON` | 6 | 15086–15118 | סידור רווחי הון לפי בעלות |
| `IPUS-TABMAS` | 5 | 13735–13736 |  |
| `MASROUT` | 5 | 13640–13640 | מיסוי במדרגות |
| `MASROUTSF` | 5 | 13734–13734 |  |
| `MISUI-HON` | 5 | 13756–13939 | מיסוי רווחי הון |
| `SICUM-MAS` | 5 | 15597–15605 |  |
| `GEMYAHID` | 4 | 12236–12236 | ניכוי גמל |
| `GEMYAHIDSF` | 4 | 12254–12254 |  |
| `BHORADAT-NIK` | 4 | 16225–16427 | הורדת ניכויים מהכנסות |
| `HISHUV-NEK-YELED-YAHID-2012` | 4 | 17782–17819 |  |
| `HEMGEM2` | 4 | 12270–12345 |  |
| `CHISHUV-ZIK-BGEMEL` | 4 | 12702–12725 |  |
| `TABMAS-LHD` | 4 | 13737–13751 |  |
| `HISHUV-HANACHA` | 4 | 5769–5807 |  |
| `HAN-GIL60` | 4 | 5818–6033 | הנחת גיל 60 |

## קשרי הקריאה בין הרוטינות המרכזיות

לכל רוטינה מרכזית — מי שהיא **קוראת** (callees). מסייע לענות "אם אשנה כאן, מה עוד רץ".

**`EZ-RIKUZHON`** (4557–4691) → `HACHANOT-HISHUV`, `HISHUV-PTORIM`  
**`BEF-B-SHA`** (4790–4972) → `BHORADAT-NIK`  
**`ZIKALMANSF`** (5051–5132) → `HISHUV-NEK-YELED-NIFRD-2012`, `HISHUV-NEK-YELED-YAHID-2012`, `ZIKYELEDSF`  
**`ZIKYSHV287`** (5260–5369) → `ZIKYSHV1287`, `ZIKYSHVSF287`  
**`ZIKYSHV096`** (5375–5482) → `ZIKYSHV1096`, `ZIKYSHVSF096`  
**`MATAN-KNASOT`** (6542–6810) → `HISHUV-MAS-LCHUL`, `MAS-REGILIM`, `SICUM-MAS`  
**`SIKBAS-SHA`** (6854–7005) → `BTIPUL-053-ZIK`, `HACOL`, `HISHUV-ZIKCHUL`, `SACH-MAS-REVHON-TELEM`, `TIKUN-TELEM-HON-CHUL-RAGIL`  
**`ZIKYSHVI287`** (7316–7424) → `ZIKYSHV1I287`, `ZIKYSHVSFI287`  
**`ZIKYSHVI096`** (7430–7538) → `ZIKYSHV1I096`, `ZIKYSHVSFI096`  
**`ZIKYELADIMI`** (7546–7626) → `HISHUV-NEK-YELED-NIFRD-2012`, `HISHUV-NEK-YELED-YAHID-2012`, `ZIKYELADIMISF`  
**`MATAN-KNASOT-I`** (7926–8157) → `HISHUV-MAS-LCHUL`, `MAS-REGILIM`, `SICUM-MAS`  
**`HAFHETSF-2`** (8176–8277) → `ITIPUL-053-ZIK`, `MASHON-TELEM`, `SIKUM-IZIK-PRISA`, `SIKUMMAS`, `SIKUMMASSF`, `SOF-MASHON`  
**`ZIKYSHV-1287`** (8577–8683) → `ZIKYSHV1-1287`, `ZIKYSHVSF-1287`  
**`ZIKYSHV-1096`** (8690–8796) → `ZIKYSHV1-1096`, `ZIKYSHVSF-1096`  
**`ZIKYELADIM-1`** (8810–8889) → `HISHUV-NEK-YELED-NIFRD-2012`, `HISHUV-NEK-YELED-YAHID-2012`, `ZIKYELADIMSF-1`  
**`BEFHEMSHECH1-SOF`** (9172–9441) → `HAN-GIL60`, `HISHUV-MAS-LCHUL`, `MAS-REGILIM`, `SICUM-MAS`  
**`SIKBAS-SHASF-1`** (9507–9659) → `BTIPUL-053-ZIK`, `HISHMESH-SHAHAR`, `HISHUV-ZIKCHUL`, `SACH-MAS-REVHON-TELEM`, `TIKUN-TELEM-HON-CHUL-RAGIL`  
**`HISHM-38B`** (9945–10169) → `BHORADAT-NIK`, `IPUS-TABMAS`, `MASROUT`, `MASROUTSF`, `MISUI-HON`  
**`ZIKYSHV-2287`** (10421–10564) → `ZIKYSHV1-2287`, `ZIKYSHVSF-2287`  
**`ZIKYSHV-2096`** (10572–10715) → `ZIKYSHV1-2096`, `ZIKYSHVSF-2096`  
**`ZIKTRUM143-2`** (10930–11042) → `TABMAS-LHD`  
**`SANK1-2`** (11119–11367) → `HISHUV-MAS-LCHUL`, `MAS-REGILIM`, `SICUM-MAS`  
**`HAFHETSF-3`** (11389–11613) → `BTIPUL-053-ZIK`, `HACOL`, `HISHUV-ZIKCHUL`, `MASHON-TELEM`, `SACH-MAS-REVHON-TELEM`, `SIKUM-BZIK-PRISA`, `SIKUMMAS`, `SIKUMMASSF`, `SOF-MASHON`, `TIKUN-TELEM-HON-CHUL-RAGIL`  
**`HUZHISH-SHAHAR-HEM`** (11682–11887) → `BHORADAT-NIK`, `IPUS-TABMAS`, `MASROUT`, `MASROUTSF`, `MISUI-HON`  
**`MISUI-HON`** (13756–13939) → `HEM-MISUI-HON`  
**`HISH-KERENH`** (14476–14669) → `HAF-KEREN-HISH`  
**`HEM-HACHANOT`** (14670–14795) → `HACHANOT-MEUHAD`, `HACHANOT-NIFRAD`, `HACHANOT-YAHID`, `NEXT-HACHANOT-HISHUV`  
**`HISHUV-PTORIM`** (15769–15985) → `H-PTOR-GIL`, `H-PTOR-KIZVA`, `HEM-HISH`, `PTOR-MEUT-YECHOLET`  
**`BHORADAT-NIK`** (16225–16427) → `HORADA-REVHON-15`, `HORADA-REVHON-20`, `HORADA-REVHON-25`, `HORADA-REVHON-30`, `HORADA-REVHON-35`  
**`IHORADAT-NIK`** (16430–16626) → `HORADA-REVHON-15`, `HORADA-REVHON-20`, `HORADA-REVHON-25`, `HORADA-REVHON-30`, `HORADA-REVHON-35`  
**`HISHUV-ZIKCHUL`** (16843–17298) → `HISHUV-CHUL-YESEF`, `HISHUV-TIKRA-RAGIL`, `SHMIRAT-ITROT-MEYUCHADIM`, `SHMIRAT-ITROT-REGILIM`, `TIKUN-ITROT-MEYUCHADIM`, `TIKUN-ITROT-REGILIM`, `TIKUN-TELEM-HON-CHUL`  

## נקודות כניסה בנפילה (fall-through)

פסקאות ללא `PERFORM`/`GO TO` מפורש — נכנסים אליהן בנפילה מהפסקה שמעליהן, או שהן שורש הזרימה:

`KLIT-I1`, `ERR`, `ERCH`, `AZMAI-GV`, `KLITAT-PRISA`, `PRIS-1`, `PRIS-2`, `RIKUZREVAHON`, `EZ-RIKUZHON`, `GIVELEUMIB`, `GIVENIKOIL`, `GIVENIKFILM`, `NIKELSINTMOPB`, `NIKMATARAB`, `NIKYAHID-SHAHARSF`, `BEF-B-SHA`, `BEFMAS-SHA-BSF`, `ZIKALMAN`, `ZIKOVEDET-NES`, `ZIKGARUSHI`

---

*נוצר מ־SHSHAZ22-Karin.TXT*

<!-- nav:start -->

---

**הקודם:** [תושב חוץ ושלב הסיום](26-foreign-finalisation.md) · [תוכן העניינים](../README.md#תוכן-העניינים) · **הבא:** [אינדקס פסקאות](71-paragraph-index.md)

<!-- nav:end -->
