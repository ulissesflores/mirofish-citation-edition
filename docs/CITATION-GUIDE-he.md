# מדריך ציטוט

**Languages:** [English](./CITATION-GUIDE.md) | [Português do Brasil](./CITATION-GUIDE-pt-BR.md) | [Italiano](./CITATION-GUIDE-it.md) | [Español](./CITATION-GUIDE-es.md) | [עברית](./CITATION-GUIDE-he.md) | [日本語](./CITATION-GUIDE-ja.md) | [简体中文](./CITATION-GUIDE-zh-CN.md)

מדריך זה מסביר כיצד לצטט את ה‑fork הזה בלי למחוק את המחברוּת המקורית של MiroFish.

## מה צריך לצטט

האובייקט העיקרי לציטוט במאגר זה הוא ה‑release הארכיוני של ה‑fork לאחר ש‑Zenodo ינפיק DOI אמיתי. לפני כן, המאגר יכול להציג מטא־דאטה לציטוט ב‑GitHub, אך אין להשתמש ב‑DOI המציין מקום בפרסום סופי.

## מתי לצטט את מהדורת הציטוט הזו

- כאשר העבודה שלכם השתמשה ישירות במהדורה העריכתית הרב־לשונית הזו.
- כאשר השחזוריות תלויה בדיוק ב‑release הארכיוני של ה‑fork הזה.
- כאשר אתם רוצים ציטוט תוכנה יציב המבוסס על DOI.

## מתי להזכיר או לצטט את הפרויקט המקורי

- כאשר דנים במחברוּת המקורית.
- כאשר דנים במימוש המקורי או בחדשנות המקורית.
- כאשר משווים בין מהדורה זו לבין מאגר ה‑upstream.

## כיצד לרשום את ה‑DOI שהונפק לאחר ה‑release הראשון

- צרו release ב‑GitHub.
- חברו את המאגר ל‑Zenodo וארכבו את ה‑release.
- רשמו את ה‑DOI הגרסאי שהונפק בתיעוד שב‑branch הראשי ובדוגמאות הציטוט האנושיות.
- אל תיצרו release שני רק כדי להטמיע את ה‑DOI בתוך הארטיפקט שכבר אורכב.

## לוגיקת המטא־דאטה במאגר זה

- `CITATION.cff` מיועד להצגת הציטוט ב‑GitHub.
- `.zenodo.json` מיועד למטא־דאטה ייעודי ל‑Zenodo ולשליטה בתפקידי תורמים.
- הנחיות הציטוט לקריאה אנושית נמצאות במסמך זה ובקובצי README.

## תבנית בסגנון APA (הכניסו את ה‑DOI שהונפק לאחר ה‑release)

BaiFu. (2026). *MiroFish Citation Edition* (גרסה 0.1.2-citation.1) [תוכנה]. Zenodo. https://doi.org/[הכניסו את ה‑DOI הגרסאי שהונפק על ידי Zenodo לאחר ה‑release הראשון]

## דוגמת BibTeX

```bibtex
@software{Baifu_MiroFish_Citation_Edition_2026,
  author  = {{BaiFu}},
  title   = {{MiroFish Citation Edition}},
  version = {0.1.2-citation.1},
  year    = {2026},
  url     = {https://github.com/ulissesflores/mirofish-citation-edition},
  doi     = {[הכניסו את ה‑DOI הגרסאי שהונפק על ידי Zenodo לאחר ה‑release הראשון]},
  note    = {fork רב־לשוני מוכן לציטוט, באצירת Ulisses Flores}
}
```

## כלל אצבע

צטטו את DOI של ה‑fork עבור המהדורה הארכיונית המדויקת שבה השתמשתם. בנוסף, הכירו במאגר ה‑upstream של MiroFish בכל פעם שהמחברוּת המקורית או המימוש המקורי חשובים.
