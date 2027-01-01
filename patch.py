#!/usr/bin/env python3
"""Responsive audit patch for Zepa-Docs (static text edits only). Idempotent."""
import pathlib, re, sys
ROOT = pathlib.Path.home() / "workspace/zepa-docs-responsive-jan1/site"
MARK = "responsive audit 2027-01-01"

MAIN_CSS = """
/* responsive audit 2027-01-01: nav never wraps (Zepa Studio), hero/code/footer fit phone+tablet */
header.top{min-width:0}
nav.topnav{flex:0 1 auto;min-width:0}
nav.topnav a{white-space:nowrap;flex:0 0 auto}
.logo,.searchbtn,.iconbtn,.langbtn{flex:0 0 auto}
.hero .badge{max-width:100%;overflow-wrap:anywhere;line-height:1.45;text-align:left}
.hero .badge i{flex:0 0 auto}
main.doc,.section,footer.site .cols,footer.site .fine{min-width:0}
main.doc p,main.doc li,main.doc td,main.doc th,.card,.feature{overflow-wrap:break-word}
.codeblock pre,.window pre{overflow-x:auto;-webkit-overflow-scrolling:touch}
.tbl{-webkit-overflow-scrolling:touch}
.tok-c{color:#8b96bd}
.drawer-nav{display:none}
aside.landing-nav{display:none}
footer.site .fine-status{max-width:100%;overflow-wrap:anywhere;line-height:1.5}
footer.site .fine-status i{flex:0 0 auto}
footer.site a{overflow-wrap:anywhere}
html[data-theme=dark] .feature .ic svg[fill="none"]{stroke:#c4b5fd}
@media(max-width:1280px){
 header.top{gap:10px;padding:0 14px}
 nav.topnav{gap:2px;margin-left:0}
 nav.topnav a{padding:7px 8px}
 .searchbtn{min-width:0;padding:7px 10px}
 .searchbtn span,.searchbtn kbd{display:none}
}
@media(max-width:1150px){.logo .ver{display:none}}
@media(max-width:1024px){
 nav.topnav a{padding:7px 6px;font-size:14px}
 .hero{grid-template-columns:minmax(0,1fr);gap:32px;padding-top:44px}
 .hero p.lead{max-width:100%}
 .features{grid-template-columns:repeat(2,minmax(0,1fr))}
}
@media(max-width:900px){
 .drawer-nav{display:block;margin-bottom:18px;padding-bottom:14px;border-bottom:1px solid var(--line)}
 aside.side{visibility:hidden;transition:transform .22s,visibility 0s .22s}
 aside.side.open{visibility:visible;transition:transform .22s}
 aside.landing-nav{display:block;position:fixed;top:var(--header);left:0;bottom:0;
  width:min(292px,86vw);height:auto;z-index:55;background:var(--bg);border-right:1px solid var(--line);
  padding:22px 14px 40px 22px;overflow-y:auto;transform:translateX(-105%);
  transition:transform .22s,visibility 0s .22s;box-shadow:var(--shadow);visibility:hidden}
 aside.landing-nav.open{transform:none;visibility:visible;transition:transform .22s}
 aside.landing-nav .drawer-nav{border-bottom:0;margin-bottom:0;padding-bottom:0}
 .features{grid-template-columns:repeat(2,minmax(0,1fr))}
 aside.side a{padding:8px 10px}
 footer.site a{padding:6px 0}
}
@media(max-width:640px){
 .features{grid-template-columns:minmax(0,1fr)}
 footer.site .fine-links{flex-wrap:wrap}
 .section h2{font-size:25px}
}
@media(max-width:480px){
 header.top{gap:6px;padding:0 10px}
 .logo{font-size:16px;gap:6px}
 .logo svg{width:22px;height:22px}
 .iconbtn{width:34px;height:34px}
 .searchbtn{padding:6px 8px}
 .langbtn{padding:6px 8px;font-size:12.5px}
 .hero .badge{border-radius:14px;font-size:12.5px;padding:6px 11px}
 .btns .btn{min-width:0;overflow-wrap:anywhere}
 .window pre{font-size:12.5px;padding:14px}
 .window .out{font-size:12.5px}
 pre{padding:14px}
 main.doc h2{font-size:21px}
 footer.site .fine{padding:16px}
 footer.site .fine-status{border-radius:12px}
 .modal .box{margin:5vh 10px 0}
}
@media(max-width:360px){
 .hero h1{font-size:30px}
 .hero{padding-left:14px;padding-right:14px}
 .section{padding-left:14px;padding-right:14px}
 main.doc{padding-left:14px;padding-right:14px}
}
"""

WEB_CSS = """
/* responsive audit 2027-01-01: hero/code/footer fit phone+tablet, drawer hidden when closed */
html,body{overflow-x:clip;max-width:100%}
img,svg,video{max-width:100%}
.header-in{min-width:0}
header nav{min-width:0}
header nav a{flex:0 0 auto}
main,.hero,.cards,.eco,footer{min-width:0}
.hero h1,.hero p,.card,.feature,.status,.callout{overflow-wrap:break-word}
.badge{max-width:100%;overflow-wrap:anywhere;line-height:1.45}
.btn{overflow-wrap:anywhere;text-align:center}
.cards{grid-template-columns:repeat(auto-fill,minmax(min(232px,100%),1fr))}
pre,.tablewrap{-webkit-overflow-scrolling:touch}
footer{overflow-wrap:anywhere;line-height:1.6}
[data-theme=dark] .num{color:#171b31}
@media(max-width:1024px){
 .hero{padding:2.2rem 1.6rem}
 .hero h1{font-size:2.35rem}
}
@media(max-width:860px){
 aside.side{visibility:hidden;transition:transform .2s ease,visibility 0s .2s}
 body.nav-open aside.side{visibility:visible;transition:transform .2s ease}
 aside.side a{padding:.55rem .65rem}
 footer{padding:2rem 1.1rem}
}
@media(max-width:640px){
 .hero{padding:1.7rem 1.15rem;border-radius:16px}
 .hero h1{font-size:1.95rem}
 .btns .btn{flex:1 1 auto}
 .step{gap:.7rem}
}
@media(max-width:430px){
 .header-in{padding:0 .7rem;gap:.45rem}
 .logo{font-size:1.05rem}
 header nav{gap:.15rem}
 header nav a{padding:.42rem .45rem;font-size:.9rem}
 header nav a.lang{padding:.42rem .6rem}
 .iconbtn{width:36px;height:36px}
 main{padding:1.35rem .95rem 3.2rem}
 .hero{padding:1.45rem 1rem}
 .hero h1{font-size:1.75rem}
 pre{padding:.9rem;font-size:.84rem}
 th,td{padding:.55rem .65rem}
}
"""

OLD_DRAWER_JS = """function drawer(open){if(side)side.classList.toggle('open',open);if(scrim)scrim.classList.toggle('open',open);}
if(menu)menu.onclick=function(){drawer(!side.classList.contains('open'));};
if(scrim)scrim.onclick=function(){drawer(false);};"""
NEW_DRAWER_JS = """function drawer(open){if(side)side.classList.toggle('open',open);if(scrim)scrim.classList.toggle('open',open);if(menu)menu.setAttribute('aria-expanded',open?'true':'false');}
if(menu)menu.onclick=function(){drawer(!(side&&side.classList.contains('open')));};
if(scrim)scrim.onclick=function(){drawer(false);};
if(side)side.querySelectorAll('a').forEach(function(a){a.addEventListener('click',function(){drawer(false);});});
addEventListener('keydown',function(e){if(e.key==='Escape')drawer(false);});"""

def patch_main(p: pathlib.Path) -> bool:
    t = p.read_text()
    if MARK in t:
        return False
    assert "</style>" in t and OLD_DRAWER_JS in t, p
    nav = re.search(r'<nav class="topnav"[^>]*>(.*?)</nav>', t, re.S)
    assert nav, p
    links = nav.group(1).strip()
    drawer = f'<div class="drawer-nav"><h4>Menu</h4>{links}</div>'
    if 'id="side"' in t:
        t, n = re.subn(r'(<aside class="side" id="side"[^>]*>)', r'\1' + drawer, t, count=1)
        assert n == 1, p
    else:  # landing pages had a menu button but no drawer at all
        landing = (f'<div class="scrim" id="scrim"></div>'
                   f'<aside class="side landing-nav" id="side" aria-label="Menu">{drawer}</aside>')
        t, n = re.subn(r'(</header>)', r'\1\n' + landing, t, count=1)
        assert n == 1, p
    t = t.replace('id="menuBtn" aria-label="Menu"', 'id="menuBtn" aria-label="Menu" aria-expanded="false"', 1)
    t = t.replace(OLD_DRAWER_JS, NEW_DRAWER_JS, 1)
    t = t.replace("</style>", MAIN_CSS + "</style>", 1)
    p.write_text(t)
    return True

def main():
    changed = []
    for p in sorted(ROOT.rglob("*.html")):
        t = p.read_text(errors="ignore")
        if 'class="topnav"' in t and patch_main(p):
            changed.append(str(p.relative_to(ROOT)))
    css = ROOT / "assets/style.css"
    t = css.read_text()
    if MARK not in t:
        css.write_text(t.rstrip() + "\n" + WEB_CSS)
        changed.append("assets/style.css")
    nf = ROOT / "404.html"
    t = nf.read_text()
    if MARK not in t:
        style = """<style>/* responsive audit 2027-01-01 */
:root{color-scheme:light dark}
*{box-sizing:border-box}
body{margin:0;font:16px/1.7 system-ui,-apple-system,"Segoe UI",Roboto,"Noto Sans Myanmar",sans-serif}
main{max-width:640px;margin:0 auto;padding:64px 20px}
h1{font-size:clamp(28px,8vw,40px);line-height:1.2;margin:0 0 12px}
a{color:#6d28d9;overflow-wrap:anywhere}
@media(prefers-color-scheme:dark){body{background:#0e1016;color:#e8eaf2}a{color:#c4b5fd}}
@media(max-width:480px){main{padding:40px 16px}}
</style>
"""
        nf.write_text(t.replace("</head>", style + "</head>", 1))
        changed.append("404.html")
    print(len(changed), "files changed")
    for c in changed:
        print(" ", c)

if __name__ == "__main__":
    main()
