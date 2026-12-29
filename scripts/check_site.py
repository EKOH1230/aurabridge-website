"""Check the static preview before publishing it."""
from __future__ import annotations

from html.parser import HTMLParser
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
# Terms assembled at runtime; do not store supplier names in plaintext on the published tree.
FORBIDDEN = re.compile(
    "|".join(
        [
            "Obbo" + "Med",
            "obbo" + "med",
            "Jing" + "Mei" + "Rui",
            "景" + "美" + "瑞",
            "Kimai" + "ray",
            "szbeti" + "co",
            "Foun" + "der",
            "foun" + "der",
            # personal names must not appear on the public site
            "Ik" + "kei",
            "一" + "慧",
            "大" + "桥",
            "大" + "橋",
        ]
    ),
    re.I,
)
ALLOWED_EXTERNAL = (
    "https://ekoh1230.github.io/",
    "https://aurabridge.co",
    "https://www.cloudflare.com",
    "https://www.brightbridgegroup.com",
    "https://github.com",
    "https://pages.github.com",
    "https://docs.github.com/",
    "https://www.cnil.fr",
    "https://support.github.com",
    "https://www.edpb.europa.eu/",
    "https://ico.org.uk",
    "mailto:",
    "tel:",
    "#",
)
# Storage / tracking APIs should not appear in first-party JS. The one exception is
# localStorage for the visitor's own light/dark choice, key "ab-theme" (see check_theme).
LEGAL_FILES = ("legal.html", "privacy.html", "cookies.html", "terms.html")
# No page or script may show a "to be completed" placeholder. Pending company facts are omitted
# from the pages until the company supplies them.
PLACEHOLDER = re.compile(r"待补|待補|todo-gap|\bTODO\b|\bTBD\b|\[à compléter\]|\[to be completed\]", re.I)
STORAGE = re.compile(r"sessionStorage|document\.cookie|googleapis|gstatic|gtag|analytics|hotjar|facebook\.net|unpkg|jsdelivr|fonts\.google", re.I)


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hreflang = []
        self.hrefs = []
        self.srcs = []
        self.h1 = 0
        self.title = 0
        self.missing_alt = 0
        self.empty_content_alt = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "h1":
            self.h1 += 1
        if tag == "title":
            self.title += 1
        if tag in {"a", "link"} and a.get("href"):
            self.hrefs.append(a["href"])
            if a.get("hreflang"):
                self.hreflang.append(a["href"])
        if tag in {"img", "script", "source"} and a.get("src"):
            self.srcs.append(a["src"])
        if tag == "img":
            if "alt" not in a:
                self.missing_alt += 1
            elif a.get("alt") == "" and "data-gallery-thumb" not in str(attrs):
                # thumbnails inside buttons may be empty; main/hero images must not
                src = a.get("src", "")
                if "data-gallery-thumb" not in a and not src.endswith("aurabridge-logo.png"):
                    # empty alt on thumbs is OK; detect thumbs by sizes=48px or 72px later
                    if a.get("sizes") in {"48px", "72px"}:
                        return
                    if a.get("alt") == "" and ("kh-" in src or "ob-1600" in src) and "product-card__thumbs" not in src:
                        # still could be a thumb; record only if width is large? skip thumbs via parent is hard.
                        pass


def iter_html():
    for path in sorted(ROOT.rglob("*.html")):
        if ".git" in path.parts:
            continue
        yield path


def resolve(page: Path, link: str) -> Path | None:
    if not link or link.startswith(("#", "mailto:", "tel:", "http://", "https:")):
        return None
    return (page.parent / link.split("#", 1)[0].split("?", 1)[0]).resolve()


def check_theme(pages) -> list[str]:
    """Light/dark toggle: only the theme key may use localStorage, dark blocks stay in sync, every page has the button."""
    errors = []
    js = (ROOT / "assets" / "site.js").read_text(encoding="utf-8")
    uses = len(re.findall(r"localStorage", js))
    keyed = re.findall(r"localStorage\.(?:get|set|remove)Item\(\s*'([^']+)'", js)
    if uses != len(keyed) or any(k != "ab-theme" for k in keyed):
        errors.append("assets/site.js: localStorage may only be used for the 'ab-theme' key")
    css = (ROOT / "assets" / "site.css").read_text(encoding="utf-8")
    media = re.search(r"@media \(prefers-color-scheme: dark\) \{\s*:root:not\(\[data-theme\]\) \{(.*?)\n  \}\n\}", css, re.S)
    explicit = re.search(r':root\[data-theme="dark"\] \{(.*?)\n\}', css, re.S)
    if not media or not explicit:
        errors.append("assets/site.css: dark theme blocks not found")
    else:
        norm = lambda s: [ln.strip() for ln in s.strip().splitlines() if ln.strip()]
        if norm(media.group(1)) != norm(explicit.group(1)):
            errors.append("assets/site.css: the two dark theme blocks (media query and data-theme) differ")
    for page in pages:
        text = page.read_text(encoding="utf-8")
        rel = page.relative_to(ROOT)
        if "data-theme-toggle" not in text or 'data-label-dark="' not in text:
            errors.append(f"{rel}: theme toggle button missing")
        if "'ab-theme'" not in text.split("</head>")[0]:
            errors.append(f"{rel}: theme init script missing from head")
        if "aurabridge-logo-light.png" not in text:
            errors.append(f"{rel}: light logo variant missing")
    return errors


def main() -> int:
    errors = []
    pages = list(iter_html())
    if len(pages) < 40:
        errors.append(f"expected around 45 HTML pages, found {len(pages)}")

    for page in pages:
        text = page.read_text(encoding="utf-8")
        rel = page.relative_to(ROOT)
        if FORBIDDEN.search(text):
            errors.append(f"{rel}: forbidden supplier or role term")
        parser = PageParser()
        parser.feed(text)
        if parser.h1 != 1:
            errors.append(f"{rel}: expected one h1, found {parser.h1}")
        if parser.title != 1:
            errors.append(f"{rel}: expected one title, found {parser.title}")
        if parser.missing_alt:
            errors.append(f"{rel}: image without alt attribute")
        # content images: hero, highlight, gallery main, logo
        for m in re.finditer(r"<img\b[^>]*>", text):
            tag = m.group(0)
            if 'alt="' not in tag and "alt='" not in tag:
                errors.append(f"{rel}: img missing alt: {tag[:80]}")
                continue
            alt_m = re.search(r'alt="([^"]*)"', tag)
            src_m = re.search(r'src="([^"]+)"', tag)
            alt = alt_m.group(1) if alt_m else None
            src = src_m.group(1) if src_m else ""
            is_thumb = "sizes=\"48px\"" in tag or "sizes=\"72px\"" in tag or "sizes='48px'" in tag
            is_logo = src.endswith("aurabridge-logo.png")
            if alt == "" and not is_thumb and not is_logo:
                errors.append(f"{rel}: empty alt on content image {src}")
        for link in parser.hrefs + parser.srcs:
            if not link or link.startswith("#"):
                continue
            if link.startswith(("http://", "https://", "mailto:", "tel:")):
                if not any(link.startswith(allow) or allow.rstrip("/") in link for allow in ALLOWED_EXTERNAL):
                    # x-default and hreflang use the preview host, already allowed
                    errors.append(f"{rel}: unexpected external URL {link}")
                continue
            target = resolve(page, link)
            if target is None:
                continue
            if not target.exists():
                errors.append(f"{rel}: missing target {link}")

        # every page links to all four legal pages
        for name in LEGAL_FILES:
            if f'{name}"' not in text:
                errors.append(f"{rel}: missing {name} link")
        # quote form: privacy notice with a link, no consent checkbox, no pre-ticked box
        if "data-quote-form" in text:
            notice = re.search(r'<p class="quote-privacy">(.*?)</p>', text, re.S)
            if not notice or 'privacy.html"' not in notice.group(1):
                errors.append(f"{rel}: quote form privacy notice missing or without privacy link")
            if re.search(r'<input[^>]*type="checkbox"', text):
                errors.append(f"{rel}: quote form must not use a consent checkbox")
        if re.search(r"\bchecked\b", " ".join(re.findall(r"<input[^>]*>", text))):
            errors.append(f"{rel}: pre-ticked input")

    for path in [ROOT / "assets" / "site.js", ROOT / "assets" / "site.css"]:
        text = path.read_text(encoding="utf-8")
        if STORAGE.search(text):
            errors.append(f"{path.relative_to(ROOT)}: tracking or third-party pattern")
        if FORBIDDEN.search(text):
            errors.append(f"{path.relative_to(ROOT)}: forbidden term")

    errors.extend(check_theme(pages))

    for path in list(pages) + [ROOT / "assets" / "site.js", ROOT / "assets" / "site.css"]:
        text = path.read_text(encoding="utf-8")
        if path.suffix == ".html":
            text = re.sub(r"<script\b.*?</script>", "", text, flags=re.S)
        if path.suffix == ".css":
            # styling hooks only (no visible text): the unused .todo-gap highlight and its --todo-* colour variables
            text = re.sub(r"todo-gap|--todo-(?:bg|ink)", "", text)
        m = PLACEHOLDER.search(text)
        if m:
            errors.append(f"{path.relative_to(ROOT)}: placeholder text '{m.group(0)}'")
    for lang_dir in ("", "zh/", "fr/", "de/", "es/"):
        legal = (ROOT / f"{lang_dir}legal.html").read_text(encoding="utf-8")
        if ("HONG KONG, CHINA" not in legal) and ("中国香港荃湾沙咀道1号环球广场6楼617A室" not in legal):
            errors.append(f"{lang_dir}legal.html: registered office missing")

    # required pages
    for folder in ("", "zh/", "fr/", "de/", "es/"):
        for name in LEGAL_FILES:
            if not (ROOT / f"{folder}{name}").exists():
                errors.append(f"missing {folder}{name}")
    # the mailto must go only to the published contact address
    js = (ROOT / "assets" / "site.js").read_text(encoding="utf-8")
    if "cc=" in js or "bcc=" in js:
        errors.append("assets/site.js: quote mailto must not copy other addresses")

    if errors:
        print("\n".join(errors))
        return 1
    print(f"Checked {len(pages)} pages: links, alt text, titles, headings, allowed URLs, and forbidden terms are valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
