# Zepa Docs

**Zepa programming language** အတွက် documentation၊ English +
Myanmar နှစ်ဘာသာ။ Live:
https://zepalang-dev.github.io/Zepa-Docs/

Language repo: [hidecard/zepa](https://github.com/hidecard/zepa)
· Org: [ZepaLang-Dev](https://github.com/ZepaLang-Dev)

## ဒီ repo ထဲမှာ ရှိတာ

- `docs/en/` — English lesson 23 ခု (`01-install.md` …
  `23-agent-examples.md`, index `README.md` ပါ)
- `docs/mm/` — အဲဒီ lesson 23 ခုပဲ Myanmar လို
- `site/` — အထက်ပါ live URL က static site (GitHub Pages,
  build မလို): `site/en/` နဲ့ `site/mm/` lesson page တွေ၊
  `site/index.html` home page
- `site/web/` — Zepa Web documentation၊
  https://zepalang-dev.github.io/Zepa-Docs/web/ အောက်မှာ
  (`site/web/en/` 16 page, `site/web/my/` 16 page)
- `docs/SDKS_EN.md` / `docs/SDKS_MM.md` — SDK install guide
- `docs/FLOW-FINAL-DETAILED.md` / `_MM.md`, `docs/FLOW-V2.3.md`,
  `docs/FRONTEND-INTEGRATION.md`, `docs/HTTP_SERVE.md` — Zepa
  Web design document တွေ (historical; တစ်ခုချင်းရဲ့ အပေါ်က
  dated status note ကို ကြည့်ပါ)
- `tools/build_site.py` — site build helper
- `index.html` — `site/` ကို redirect; `404.html` — not-found page

## အခြေအနေ

အခြေအနေ အမှန် (2026-12-31): Zepa **v2.14.0** က Latest ပါ
(Linux + Windows binary; macOS ကျန်သေး; `self_hosted=false`;
B4 က Linux + Windows partial ပဲ)။ `http_serve` က master မှာ
v2.15 အတွက် ရှိပြီး v2.14 ထဲ **မပါ**ပါ။ Registry live:
**79 packages**, `web` **0.2.0**, ကျန်တာ 0.1.0, signing
ကျန်သေး (checksum-only)။ Zepa Web dispatch core က v2.14 ထဲ
ပါတယ်; argon2id ကျန်သေး (အခု iterated SHA-256); SQLite
တကယ် run ရပြီး postgres/mysql/redis/mongodb က
builder/protocol-ready အဆင့်၊ TCP driver လိုသေးတယ်;
Inertia adapter verification ကျန်သေးတယ်။

## ဆက်စပ်တာ

- Language: [hidecard/zepa](https://github.com/hidecard/zepa)
- Zepa Web framework: [ZepaLang-Dev/zepa-web](https://github.com/ZepaLang-Dev/zepa-web)
- Zepa Web docs repo: [ZepaLang-Dev/zepa-web-docs](https://github.com/ZepaLang-Dev/zepa-web-docs)
  (live: https://zepalang-dev.github.io/zepa-web-docs/site/)
- Playground: [Zepa Studio](https://zepalang-dev.github.io/zepa-studio/)
  (mirror entry 88 ခု, WASM v2.14.0 pin)
- Agent Skills + MCP: [ZepaLang-Dev/zepa-skills](https://github.com/ZepaLang-Dev/zepa-skills)
  (v0.2.0)
- Org: [ZepaLang-Dev](https://github.com/ZepaLang-Dev)

## AI agents

Claude Code, Codex, Cursor တို့ကို တကယ့် Zepa သင်ပေးဖို့
[zepa-skills](https://github.com/ZepaLang-Dev/zepa-skills)
(Agent Skills + MCP server, compiler နဲ့ verify လုပ်ပြီး) ကို
သုံးပါ။ Install: အဲဒီ repo ကို clone လုပ်ပြီး `skills/`
folder တွေကို agent ရဲ့ skills directory ထဲ copy ကူးပါ;
Claude Code / Codex / Cursor setup နဲ့ MCP configuration
အတွက် သူ့ README ကို ကြည့်ပါ။

MIT။ Topics: zepa, programming-language, docs။
