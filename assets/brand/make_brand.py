# SPDX-License-Identifier: AGPL-3.0-only
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
# ruff: noqa: E501  (the translated strings of the pictures are long lines on purpose)
"""Draw the README pictures as code, in the seven languages of the READMEs, light and dark.

Every number in a picture is read from the repository: the number of languages is the count of the
``README-*.md`` files, and the edition, the upstream release and the version DOI are read from
``CITATION.cff``. None is typed here.

Claim map (no picture without a claim)
--------------------------------------
- ``banner-<lang>-{light,dark}.svg``: the title and the thesis (original authorship stays with the
  upstream authors, as ``NOTICE.md`` says); the headline number is the count of languages.
- ``cards-<lang>-{light,dark}.svg``: the languages, the licence kept from upstream
  (``license`` in ``CITATION.cff``), the upstream release the edition is anchored to (``version``)
  and the Zenodo version DOI to cite (``doi``).

The English README files use the pictures without a language code; the others use ``pt-BR``,
``es``, ``it``, ``he``, ``ja`` and ``zh-CN``. Hebrew pictures are drawn mirrored, right to left.
Text is converted to outlines and the SVG hash salt is fixed, so the pictures look the same
without any installed font and do not change between runs. Bidirectional text needs matplotlib 3.11
or newer; drawing the Japanese and Chinese pictures needs a font with those glyphs on the machine
that runs this script (the committed SVG files do not).

Inputs
------
- ``CITATION.cff`` and the ``README-*.md`` file names (read only).

Outputs
-------
- Deterministic SVG files and ``numbers.json`` in ``assets/brand/``; one summary line is printed.

Usage
-----
    PYTHONDONTWRITEBYTECODE=1 python assets/brand/make_brand.py

Status
------
Presentation tooling for the READMEs; it is not part of the upstream software.

Author
------
Carlos Ulisses Flores, ORCID https://orcid.org/0000-0002-6034-7765

Repository
----------
https://github.com/ulissesflores/mirofish-citation-edition
"""

import json
import logging
import re
from pathlib import Path

import matplotlib
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle

REPO = "mirofish-citation-edition"
ACCENT = ("#1D4ED8", "#6EA8FE")
SECOND = ("#0F766E", "#2DD4BF")
FONTS = ["DejaVu Sans", "Hiragino Kaku Gothic ProN", "Heiti SC"]
ROOT = Path(__file__).resolve().parents[2]


def cff(key):
    """Read one top-level scalar of ``CITATION.cff``.

    Parameters
    ----------
    key : str
        Field name, for example ``version``.

    Returns
    -------
    str
        The value without quotes.
    """
    text = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    return re.search(rf'^{key}:\s*"?([^"\n]+)"?\s*$', text, re.M).group(1).strip()


def sheet():
    """Write ``numbers.json``, the sheet of numbers that a test compares with the repository."""
    data = {
        "languages": len(list(ROOT.glob("README-*.md"))),
        "license": cff("license"),
        "edition": cff("version"),
        "doi": cff("doi"),
    }
    (Path(__file__).resolve().parent / "numbers.json").write_text(
        json.dumps(data, indent=2) + "\n", encoding="utf-8"
    )


def numbers(lang):
    """Read the numbers of the pictures from the repository.

    Parameters
    ----------
    lang : str
        Language key of ``LANGS``.

    Returns
    -------
    dict
        ``hero`` and ``sub`` for the banner and ``cards`` for the card row.
    """
    languages = len(list(ROOT.glob("README-*.md")))
    edition = cff("version")
    doi = cff("doi")
    fmt = {"up": edition.split("-")[0], "doi": doi, "edition": edition, "n": languages}
    return {
        "hero": {"value": str(languages)},
        "sub": fmt,
        "cards": [
            {"value": str(languages)},
            {"value": cff("license").replace("-only", "")},
            {"value": fmt["up"], "fmt": fmt},
            {"value": doi.rsplit(".", 1)[-1], "fmt": fmt},
        ],
    }


def mark(c, t, x, y):
    """Draw the mark: citation brackets around a DOI dot.

    Parameters
    ----------
    c : Canvas
        Drawing surface.
    t : dict
        Theme colours.
    x, y : float
        Left end and height of the mark.
    """
    for bx, sign in ((x, 1), (x + 46, -1)):
        c.rect(bx, y - 9, 1.6, 18, fc=t["accent"], ec="none")
        c.rect(
            bx, y + 7.4 if sign else y, 7 * sign if sign > 0 else -7, 1.6, fc=t["accent"], ec="none"
        )
        c.rect(bx, y - 9, 7 * sign if sign > 0 else -7, 1.6, fc=t["accent"], ec="none")
    c.dot(x + 23, y, 5, fc=t["accent"], ec="none")

LATIN = re.compile(r"[A-Za-z0-9](?:[\w./: -]*[A-Za-z0-9])?", re.ASCII)

LANGS = {
    "en": {
        "dec": ".",
        "rtl": False,
        "kicker": "UNOFFICIAL CITATION EDITION OF MIROFISH · AGPL-3.0",
        "title": ("MiroFish Citation Edition", "made to be cited, with credit kept."),
        "thesis": "Original authorship stays with BaiFu (666ghj) and the upstream contributors.",
        "sub": "Upstream release v{up} · Zenodo DOI {doi} · {n} languages",
        "hero": "languages of the documentation:\nREADME, notice, changelog,\ncitation guide and FAQ",
        "cards": (
            (
                "LANGUAGES",
                "English, Portuguese (Brazil), Spanish,\nItalian, Hebrew, Japanese and Chinese.",
            ),
            ("LICENSE", "Kept from upstream; the attribution\nis in NOTICE."),
            ("UPSTREAM RELEASE ANCHOR", "Edition {edition},\nread from CITATION.cff."),
            ("ZENODO RECORD", "Version DOI {doi}:\nthe one to cite for this edition."),
        ),
    },
    "pt-BR": {
        "dec": ",",
        "rtl": False,
        "kicker": "EDIÇÃO DE CITAÇÃO NÃO OFICIAL DO MIROFISH · AGPL-3.0",
        "title": ("MiroFish Citation Edition", "feita para ser citada, com crédito mantido."),
        "thesis": "A autoria original continua com BaiFu (666ghj) e os colaboradores do upstream.",
        "sub": "Versão upstream v{up} · DOI do Zenodo {doi} · {n} idiomas",
        "hero": "idiomas da documentação:\nLEIA-ME, aviso, changelog,\nguia de citação e FAQ",
        "cards": (
            (
                "IDIOMAS",
                "Inglês, português (Brasil), espanhol,\nitaliano, hebraico, japonês e chinês.",
            ),
            ("LICENÇA", "Mantida do upstream; a atribuição\nestá em NOTICE."),
            ("VERSÃO BASE DO UPSTREAM", "Edição {edition},\nlida do CITATION.cff."),
            ("REGISTRO NO ZENODO", "DOI da versão {doi}:\ncite este para a edição."),
        ),
    },
    "es": {
        "dec": ",",
        "rtl": False,
        "kicker": "EDICIÓN DE CITA NO OFICIAL DE MIROFISH · AGPL-3.0",
        "title": ("MiroFish Citation Edition", "hecha para citarse, con créditos intactos."),
        "thesis": "La autoría original sigue siendo de BaiFu (666ghj) y los colaboradores del upstream.",
        "sub": "Versión upstream v{up} · DOI de Zenodo {doi} · {n} idiomas",
        "hero": "idiomas de la documentación:\nLÉEME, aviso, changelog,\nguía de cita y FAQ",
        "cards": (
            ("IDIOMAS", "Inglés, portugués (Brasil), español,\nitaliano, hebreo, japonés y chino."),
            ("LICENCIA", "Se mantiene la del upstream; la\natribución está en NOTICE."),
            ("VERSIÓN BASE DEL UPSTREAM", "Edición {edition},\nleída de CITATION.cff."),
            ("REGISTRO DE ZENODO", "DOI de la versión {doi}:\ncítalo para esta edición."),
        ),
    },
    "it": {
        "dec": ",",
        "rtl": False,
        "kicker": "EDIZIONE DI CITAZIONE NON UFFICIALE DI MIROFISH · AGPL-3.0",
        "title": ("MiroFish Citation Edition", "pensata per essere citata, crediti intatti."),
        "thesis": "La paternità originale resta di BaiFu (666ghj) e dei collaboratori dell'upstream.",
        "sub": "Versione upstream v{up} · DOI di Zenodo {doi} · {n} lingue",
        "hero": "lingue della documentazione:\nREADME, avviso, changelog,\nguida alla citazione e FAQ",
        "cards": (
            (
                "LINGUE",
                "Inglese, portoghese (Brasile), spagnolo,\nitaliano, ebraico, giapponese e cinese.",
            ),
            ("LICENZA", "Ereditata dall'upstream; l'attribuzione\nè in NOTICE."),
            ("VERSIONE UPSTREAM DI BASE", "Edizione {edition},\nletta da CITATION.cff."),
            ("RECORD DI ZENODO", "DOI della versione {doi}:\nda citare per questa edizione."),
        ),
    },
    "he": {
        "dec": ".",
        "rtl": True,
        "kicker": "מהדורת ציטוט לא רשמית של MIROFISH · AGPL-3.0",
        "title": ("MiroFish Citation Edition", "נועדה לציטוט, עם שמירת הקרדיט."),
        "thesis": "היצירה המקורית נשארת מיוחסת ל-BaiFu (666ghj) ולתורמי ה-upstream.",
        "sub": "גרסת upstream v{up} · DOI של Zenodo {doi} · {n} שפות",
        "hero": "שפות התיעוד: קובץ README,\nהודעה, changelog,\nמדריך ציטוט ושאלות נפוצות",
        "cards": (
            ("שפות", "אנגלית, פורטוגזית (ברזיל), ספרדית,\nאיטלקית, עברית, יפנית וסינית."),
            ("רישיון", "נשמר מה-upstream; הייחוס\nנמצא ב-NOTICE."),
            ("גרסת upstream בסיס", "מהדורה {edition},\nנקראת מ-CITATION.cff."),
            ("רשומת Zenodo", "DOI של הגרסה {doi}:\nזה שמצטטים עבור מהדורה זו."),
        ),
    },
    "ja": {
        "dec": ".",
        "rtl": False,
        "kicker": "MIROFISH の非公式引用版 · AGPL-3.0",
        "title": ("MiroFish Citation Edition", "引用されるために。クレジットはそのまま。"),
        "thesis": "原著作者は引き続き BaiFu (666ghj) と上流の貢献者です。",
        "sub": "上流リリース v{up} · Zenodo DOI {doi} · {n} 言語",
        "hero": "ドキュメントの言語：\nREADME、NOTICE、変更履歴、\n引用ガイド、FAQ",
        "cards": (
            (
                "言語",
                "英語、ポルトガル語（ブラジル）、\nスペイン語、イタリア語、ヘブライ語、\n日本語、中国語。",
            ),
            ("ライセンス", "上流から継承。帰属表示は\nNOTICE にあります。"),
            ("上流リリースの基準", "エディション {edition}、\nCITATION.cff から取得。"),
            ("ZENODO レコード", "バージョン DOI {doi}：\nこの版の引用に使用。"),
        ),
    },
    "zh-CN": {
        "dec": ".",
        "rtl": False,
        "kicker": "MIROFISH 非官方引用版 · AGPL-3.0",
        "title": ("MiroFish Citation Edition", "为被引用而生，署名保持不变。"),
        "thesis": "原作者仍为 BaiFu (666ghj) 及上游贡献者。",
        "sub": "上游版本 v{up} · Zenodo DOI {doi} · {n} 种语言",
        "hero": "文档语言：\nREADME、声明、变更日志、\n引用指南和常见问题",
        "cards": (
            ("语言", "英语、葡萄牙语（巴西）、西班牙语、\n意大利语、希伯来语、日语和中文。"),
            ("许可证", "沿用上游；署名信息\n在 NOTICE 中。"),
            ("所基于的上游版本", "版本 {edition}，\n读取自 CITATION.cff。"),
            ("ZENODO 记录", "版本 DOI {doi}：\n引用本版时使用。"),
        ),
    },
}


# ---------------------------------------------------------------------------------------------
# Drawing engine (shared by the repositories; the content above it is the only difference)
# ---------------------------------------------------------------------------------------------
OUT = Path(__file__).resolve().parent


def themes():
    """Return the light and dark colour sets, built from the accent colours of this repository.

    Returns
    -------
    dict
        Theme name -> colours.
    """
    base = {
        "light": {
            "bg": "#F6F8FA",
            "ink": "#0B1B2B",
            "muted": "#5B6B7B",
            "line": "#D8DEE4",
            "card": "#FFFFFF",
        },
        "dark": {
            "bg": "#0D1117",
            "ink": "#E6EDF3",
            "muted": "#9BA7B4",
            "line": "#30363D",
            "card": "#161B22",
        },
    }
    for i, name in enumerate(("light", "dark")):
        base[name]["accent"] = ACCENT[i]
        base[name]["second"] = SECOND[i]
    return base


def setup():
    """Fix the backend, the font list and the SVG hash salt, so the output does not vary."""
    matplotlib.use("Agg")
    logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)
    fonts = globals().get("FONTS", ["DejaVu Sans"])
    plt.rcParams.update({"font.family": fonts, "svg.fonttype": "path", "svg.hashsalt": REPO})


def localize(value, lang):
    """Write a number in the format of one language.

    Parameters
    ----------
    value : str
        The number as English writes it (``,`` for thousands, ``.`` for decimals).
    lang : str
        Language key of ``LANGS``.

    Returns
    -------
    str
        The same number with the separators of ``lang``.
    """
    if LANGS[lang]["dec"] == ".":
        return value
    return value.translate(str.maketrans({",": ".", ".": ","}))


class Canvas:
    """A figure whose axes span the whole canvas in points, drawn from the left or the right.

    With ``rtl`` true every x coordinate is mirrored and the horizontal alignment flips, so one
    layout serves Hebrew too.

    Parameters
    ----------
    width, height : int
        Canvas size in points (one unit is one point, so font sizes share the scale).
    color : str
        Background colour.
    rtl : bool
        Draw mirrored, right to left.
    """

    def __init__(self, width, height, color, rtl=False):
        """Create the figure and its full-canvas axes (see the class docstring)."""
        self.fig = plt.figure(figsize=(width / 72, height / 72), facecolor=color)
        self.ax = self.fig.add_axes((0, 0, 1, 1))
        self.ax.set_xlim(0, width)
        self.ax.set_ylim(0, height)
        self.ax.axis("off")
        self.width, self.rtl = width, rtl

    def _x(self, x, w=0):
        """Return the left edge of a box that starts at ``x`` in the left-to-right layout."""
        return self.width - x - w if self.rtl else x

    def box(self, x, y, w, h, radius, **kw):
        """Draw a rounded rectangle, mirrored when ``rtl``.

        Parameters
        ----------
        x, y : float
            Lower-left corner in the left-to-right layout.
        w, h : float
            Width and height.
        radius : float
            Corner radius.
        **kw
            Passed to ``FancyBboxPatch``.
        """
        style = f"round,pad=0,rounding_size={radius}"
        self.ax.add_patch(FancyBboxPatch((self._x(x, w), y), w, h, boxstyle=style, **kw))

    def rect(self, x, y, w, h, **kw):
        """Draw a plain rectangle, mirrored when ``rtl``.

        Parameters
        ----------
        x, y : float
            Lower-left corner in the left-to-right layout.
        w, h : float
            Width and height.
        **kw
            Passed to ``Rectangle``.
        """
        self.ax.add_patch(Rectangle((self._x(x, w), y), w, h, **kw))

    def dot(self, x, y, r, **kw):
        """Draw a circle centred at (x, y), mirrored when ``rtl``.

        Parameters
        ----------
        x, y : float
            Centre in the left-to-right layout.
        r : float
            Radius.
        **kw
            Passed to ``Circle``.
        """
        self.ax.add_patch(Circle((self._x(x), y), r, **kw))

    def text(self, x, y, s, maxw=None, ha="left", **kw):
        """Write ``s`` at (x, y); shrink the font if it is wider than ``maxw`` points.

        Parameters
        ----------
        x, y : float
            Anchor point in the left-to-right layout.
        s : str
            Text.
        maxw : float, optional
            Maximum width in points; translations differ in length and must not overflow.
        ha : str
            Horizontal alignment (``left``, ``right`` or ``center``), flipped when ``rtl``.
        **kw
            Passed to ``Axes.text``.
        """
        if self.rtl:
            x, ha = self.width - x, {"left": "right", "right": "left"}.get(ha, ha)
            # Each line runs from right to left, also when it starts with a Latin word, and each
            # Latin or numeric run (a name, a DOI) is isolated so its parts keep their order.
            lines = (LATIN.sub("\u2066\\g<0>\u2069", line) for line in s.split("\n"))
            s = "\n".join("\u200f" + line for line in lines)
        t = self.ax.text(x, y, s, ha=ha, **kw)
        if maxw:
            width = t.get_window_extent(self.fig.canvas.get_renderer()).width * 72 / self.fig.dpi
            if width > maxw:
                factor = maxw / width * 0.98
                t.set_fontsize(t.get_fontsize() * factor)
                if factor < 0.9:
                    print(f"warning: text shrunk to {factor:.0%}: {s!r}")

    def save(self, path, color):
        """Write the SVG with no date in its metadata and close the figure.

        Parameters
        ----------
        path : pathlib.Path
            Output file.
        color : str
            Background colour.
        """
        self.fig.savefig(path, facecolor=color, metadata={"Date": None})
        plt.close(self.fig)


def stem(piece, lang, theme):
    """Name one brand picture: English keeps ``<piece>-<theme>.svg``, the others add the language.

    Parameters
    ----------
    piece : str
        ``banner`` or ``cards``.
    lang : str
        Language key of ``LANGS``.
    theme : str
        ``light`` or ``dark``.

    Returns
    -------
    pathlib.Path
        The output path.
    """
    return OUT / (f"{piece}-{theme}.svg" if lang == "en" else f"{piece}-{lang}-{theme}.svg")


def banner(lang, theme, t, nums):
    """Draw the README banner: kicker, two-line title, thesis, subtitle and one headline number.

    Parameters
    ----------
    lang : str
        Language key of ``LANGS``.
    theme : str
        Theme name, used in the file name.
    t : dict
        Theme colours.
    nums : dict
        Output of ``numbers()``.
    """
    L = LANGS[lang]
    c = Canvas(1280, 320, t["bg"], L["rtl"])
    c.rect(0, 312, 1280, 8, fc=t["accent"], ec="none")
    mark(c, t, 64, 268)
    c.text(150, 266, L["kicker"], maxw=700, color=t["muted"], fontsize=13, va="center")
    hero = nums.get("hero")
    wide = 820 if hero else 1150
    bold = {"color": t["ink"], "fontsize": 40, "fontweight": "bold"}
    c.text(64, 206, L["title"][0], maxw=wide, **bold)
    c.text(64, 150, L["title"][1], maxw=wide, **bold)
    c.text(64, 92, L["thesis"], maxw=wide, color=t["accent"], fontsize=17)
    c.text(64, 52, L["sub"].format(**nums["sub"]), maxw=wide, color=t["muted"], fontsize=13)
    if hero:
        c.box(930, 52, 286, 216, 10, fc=t["card"], ec=t["line"], lw=1)
        c.text(954, 196, hero["value"], maxw=240, color=t["accent"], fontsize=54, fontweight="bold")
        c.text(954, 150, L["hero"], maxw=240, color=t["ink"], fontsize=14, va="top")
        if hero.get("bar") is not None:
            c.box(954, 72, 238, 14, 4, fc=t["line"], ec="none")
            c.box(954, 72, max(238 * hero["bar"], 8), 14, 4, fc=t["accent"], ec="none")
    c.save(stem("banner", lang, theme), t["bg"])


def cards(lang, theme, t, nums):
    """Draw the row of finding cards: a number, what it counts and a short reading.

    Parameters
    ----------
    lang : str
        Language key of ``LANGS``.
    theme : str
        Theme name, used in the file name.
    t : dict
        Theme colours.
    nums : dict
        Output of ``numbers()``.
    """
    L = LANGS[lang]
    n = len(L["cards"])
    gap, margin = 20, 30
    w = (1280 - 2 * margin - gap * (n - 1)) / n
    c = Canvas(1280, 300, t["bg"], L["rtl"])
    for i, ((label, note), card) in enumerate(zip(L["cards"], nums["cards"], strict=True)):
        x = margin + i * (w + gap)
        c.box(x, 24, w, 252, 10, fc=t["card"], ec=t["line"], lw=1)
        c.rect(x + 22, 246, 36, 4, fc=t["accent"] if i % 2 == 0 else t["second"], ec="none")
        c.text(x + 22, 222, label, maxw=w - 44, color=t["muted"], fontsize=12, va="center")
        c.text(
            x + 22, 160, card["value"], maxw=w - 44, color=t["ink"], fontsize=46, fontweight="bold"
        )
        if card.get("bar") is not None:
            c.box(x + 22, 128, w - 44, 10, 3, fc=t["line"], ec="none")
            c.box(x + 22, 128, max((w - 44) * card["bar"], 6), 10, 3, fc=t["accent"], ec="none")
        note = note.format(**card.get("fmt", {}))
        c.text(
            x + 22, 108, note, maxw=w - 44, color=t["ink"], fontsize=13, va="top", linespacing=1.4
        )
    c.save(stem("cards", lang, theme), t["bg"])


def main():
    """Draw every banner and every card row, in every language, light and dark."""
    setup()
    nums_by_lang = {lang: numbers(lang) for lang in LANGS}
    for lang in LANGS:
        for theme, t in themes().items():
            banner(lang, theme, t, nums_by_lang[lang])
            if globals().get("CARDS", True):
                cards(lang, theme, t, nums_by_lang[lang])
    write_sheet = globals().get("sheet")
    if write_sheet:
        write_sheet()
    per_language = 4 if globals().get("CARDS", True) else 2
    print(f"drew {len(LANGS) * per_language} pictures in {OUT}")


if __name__ == "__main__":
    main()
