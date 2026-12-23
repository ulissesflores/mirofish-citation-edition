<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/brand/banner-he-light.svg">
  <img src="assets/brand/banner-he-dark.svg" width="100%" alt="MiroFish Citation Edition: מהדורה לא רשמית שנועדה לציטוט, כשהיצירה המקורית נשארת מיוחסת ל-BaiFu (666ghj) ולתורמי ה-upstream">
</picture>

# MiroFish Citation Edition

[![License: AGPL-3.0](https://img.shields.io/badge/License-AGPL--3.0-blue.svg)](./LICENSE)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.19189253.svg)](https://doi.org/10.5281/zenodo.19189253)
[![CITATION.cff](https://img.shields.io/badge/CITATION.cff-valid-success.svg)](./CITATION.cff)
[![Upstream](https://img.shields.io/badge/upstream-666ghj%2FMiroFish-black.svg)](https://github.com/666ghj/MiroFish)
[![Languages](https://img.shields.io/badge/languages-7-informational.svg)](./README.md)

> מהדורה לא רשמית של MiroFish שנועדה לציטוט: אותה תוכנה, עם מטא-נתוני ציטוט, גרסה מאורכבת עם DOI ותיעוד בשבע שפות.

**Languages:** [Hub](./README.md) | [English](./README-EN.md) | [Português do Brasil](./README-pt-BR.md) | [Italiano](./README-it.md) | [Español](./README-es.md) | **עברית** | [日本語](./README-ja.md) | [简体中文](./README-zh-CN.md)

<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/brand/cards-he-light.svg">
  <img src="assets/brand/cards-he-dark.svg" width="100%" alt="ארבע עובדות שנקראו מהמאגר: 7 שפות תיעוד, רישיון AGPL-3.0 שנשמר מה-upstream, גרסת ה-upstream v0.1.2 שאליה המהדורה מעוגנת, ו-DOI הגרסה של Zenodo‏ 10.5281/zenodo.19189253 לציטוט">
</picture>

<p align="center"><picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/demo/cite-light.gif">
  <img src="assets/demo/cite-dark.gif" width="100%" alt="מסוף: uvx cffconvert --validate מדווח שמטא-נתוני הציטוט תואמים לסכמה בגרסה 1.2.0, ו-uvx cffconvert -f apalike מדפיס את הציטוט בסגנון APA עם ה-DOI של Zenodo">
</picture></p>
<p align="center"><sub>הקלטת מסוף משורש המאגר: מטא-נתוני הציטוט מאומתים והציטוט בסגנון APA מודפס. דורש <code>uv</code>; הוקלט עם vhs מתוך <code>assets/demo/cite-*.tape</code>; הטקסט במסוף באנגלית.</sub></p>

## מהו המאגר הזה

זהו fork עריכתי וארכיוני של **MiroFish**. התוכנה היא זו שב-commit `1536a79` של ה-upstream, בלי שינוי בקוד: המהדורה הזאת משנה רק תיעוד, מטא-נתונים, איורים ותהליכי עבודה של המאגר.

היא קיימת כדי שעבודה שהשתמשה ב-MiroFish תוכל לצטט גרסה אחת קבועה ומאורכבת.

## מהו MiroFish

מחבריו מציגים את MiroFish כמנוע חיזוי עם סוכנים רבים ואינטליגנציית נחיל: הוא מקבל חומר מן העולם האמיתי, בונה עולם מדומה ומניח לסוכנים לפעול בו זה מול זה כדי לכתוב דוחות תרחיש. המהדורה הזאת לא בחנה את התחזיות.

## איך לצטט

כדי לצטט בדיוק את המהדורה המאורכבת הזאת, השתמשו ב-DOI של הגרסה `10.5281/zenodo.19189253`:

> BaiFu. (2026). *MiroFish Citation Edition* (Version 0.1.2-citation.1) [Computer software]. Zenodo. https://doi.org/10.5281/zenodo.19189253

מחברוּת, תכנון או מימוש מקוריים: צטטו או הזכירו גם את מאגר ה-upstream, <https://github.com/666ghj/MiroFish>.

הכפתור “Cite this repository” של GitHub קורא את [`CITATION.cff`](./CITATION.cff). BibTeX ומקרים נוספים נמצאים ב[מדריך הציטוט](./docs/CITATION-GUIDE-he.md).

## מחברוּת

מחברוּת התוכנה נשארת של **BaiFu (GitHub: 666ghj)** ושל תורמי ה-upstream. **Carlos Ulisses Flores** עורך, מתרגם ומתחזק את מהדורת הציטוט הזאת, ואינו מחבר של התוכנה. ה-DOI מזהה את הגרסה המאורכבת של ה-fork הזה; הוא אינו משנה מי כתב את התוכנה.

## קבצים שנוספו במהדורה זו

- קובצי `CITATION.cff`, `codemeta.json`, `.zenodo.json`: מטא-נתוני ציטוט וארכיון
- קובצי `NOTICE*.md`: מחברוּת ומקור
- קובצי `docs/CITATION-GUIDE*.md`, `docs/FAQ*.md`, `CHANGELOG*.md`: מדריך, שאלות והיסטוריה
- הקובץ `llms.txt`: מפה קצרה של המאגר למודלי שפה
- הקבצים `_README.md`, `_README-EN.md`: קובצי ה-README המקוריים של ה-upstream
- התיקיות `assets/`, `tests/`: האיורים, ההקלטה ובדיקה

הקובץ `codemeta.json` והתיקיות `assets/` ו-`tests/` נוספו אחרי הגרסה המאורכבת ואינם כלולים בה.

## מצב המאגר

- בסיס ה-upstream: ‏`v0.1.2` ועוד ה-commit `1536a79`, שמשנה רק קישור ב-README
- המהדורה הזאת: `0.1.2-citation.1`, תג `v0.1.2-citation.1`
- קובצי החבילה שומרים על גרסת ה-upstream, `0.1.0`
- הגרסה המאורכבת: <https://doi.org/10.5281/zenodo.19189253>
- רישיון: AGPL-3.0, נשמר מה-upstream; ‏CC-BY-4.0 בקבצים שכותרתם מציינת זאת

## קישורים

- [מאגר ה-upstream](https://github.com/666ghj/MiroFish)
- [דף הפרויקט](https://ulissesflores.com/he/repositorios/mirofish-citation-edition)
- [מדריך הציטוט](./docs/CITATION-GUIDE-he.md)
- [הודעת מחברוּת](./NOTICE-he.md)
- [שאלות נפוצות](./docs/FAQ-he.md)
- [llms.txt](./llms.txt)

---

בעריכת **Carlos Ulisses Flores** · [ulissesflores.com](https://ulissesflores.com) · [ORCID](https://orcid.org/0000-0002-6034-7765)
