#!/usr/bin/env python3
"""Fix Zepa Docs sidebar overlapping / not offset below the top header.

Root cause (measured, headless Chromium, clone @ 55bc8fb):
  Main docs (52 pages, inline CSS) had `html,body{overflow-x:hidden}` from the
  2026-12-25 responsive fix. overflow-x:hidden on html/body turns body into a
  scroll container and silently breaks position:sticky: on scroll the header
  (sticky, top:0) and the sidebar (sticky, top:var(--header)=60px) both
  scrolled away (header top -641, sidebar top -581 at scrollY 641), so the
  sidebar was never held below a fixed header. On phone the fixed drawer
  stayed at top:60px while the header scrolled off, leaving a 60px strip of
  page above the drawer.
  Zepa Web docs (34 pages, site/web/assets/style.css) had no such rule and
  already pinned correctly (header 0..60, sidebar top 60 while scrolled).

Fix, all pages:
  1. overflow-x:hidden -> hidden+clip cascade on html,body (clip does not
     create a scroll container, so sticky works; old browsers keep hidden).
  2. Explicit offset block appended last: sidebar + TOC rail pin at
     top:var(--header) / var(--header-h) (flush below the 60px header),
     height calc(100vh/dvh - header); mobile drawer + scrim start at the
     same offset. Applied to both stylesheet copies (site/assets/style.css
     and site/web/assets/style.css, identical at HEAD; web pages load the
     latter) so the copies stay in step.

Idempotent. Usage: patch.py [clone-dir]  (default ~/workspace/zepa-docs-responsive-jan1)
"""
import pathlib, sys

MARK = "sidebar offset fix 2027-01-01"
ROOT = pathlib.Path(sys.argv[1]).expanduser() if len(sys.argv) > 1 else \
    pathlib.Path.home() / "workspace/zepa-docs-responsive-jan1"
SITE = ROOT / "site"

MAIN_CSS = """
/* sidebar offset fix 2027-01-01: sidebar/toc pin below the fixed-height
   header (top = header height), never under/over it; clip keeps sticky alive */
html,body{overflow-x:hidden;overflow-x:clip}
aside.side,aside.toc{top:var(--header);height:calc(100vh - var(--header));height:calc(100dvh - var(--header))}
@media(max-width:900px){
 aside.side{top:var(--header);height:calc(100vh - var(--header));height:calc(100dvh - var(--header))}
 aside.landing-nav{top:var(--header)}
 .scrim{inset:var(--header) 0 0}
}
"""

WEB_CSS = """
/* sidebar offset fix 2027-01-01: sidebar/toc pin below the fixed-height
   header (top = header height), never under/over it; clip keeps sticky alive */
html,body{overflow-x:hidden;overflow-x:clip}
aside.side,aside.toc-rail{top:var(--header-h);height:calc(100vh - var(--header-h));height:calc(100dvh - var(--header-h))}
@media(max-width:860px){
 aside.side{inset:var(--header-h) auto 0 0;height:calc(100vh - var(--header-h));height:calc(100dvh - var(--header-h))}
}
"""

OLD_OVERFLOW = "html,body{overflow-x:hidden;max-width:100%}"
NEW_OVERFLOW = "html,body{overflow-x:hidden;overflow-x:clip;max-width:100%}"


def patch_main(p: pathlib.Path) -> bool:
    t = p.read_text()
    if MARK in t:
        return False
    assert "</style>" in t and 'class="topnav"' in t, p
    assert OLD_OVERFLOW in t, f"overflow rule not found: {p}"
    t = t.replace(OLD_OVERFLOW, NEW_OVERFLOW, 1)
    t = t.replace("</style>", MAIN_CSS + "</style>", 1)
    p.write_text(t)
    return True


def main():
    assert SITE.is_dir(), f"no site/ under {ROOT}"
    changed = []
    main_pages = [p for p in sorted(SITE.rglob("*.html"))
                  if 'class="topnav"' in p.read_text(errors="ignore")]
    for p in main_pages:
        if patch_main(p):
            changed.append(str(p.relative_to(ROOT)))
    for rel in ("site/assets/style.css", "site/web/assets/style.css"):
        css = ROOT / rel
        t = css.read_text()
        if MARK not in t:
            css.write_text(t.rstrip() + "\n" + WEB_CSS)
            changed.append(rel)
    print(len(changed), "files changed (main pages seen:", len(main_pages), ")")
    for c in changed:
        print(" ", c)


if __name__ == "__main__":
    main()
