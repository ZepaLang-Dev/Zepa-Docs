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

အခြေအနေ အမှန် (2027-01-02): Zepa **v2.15.0** က Latest ပါ (Linux + Windows + macOS arm64 binary၊ .sha256/.asc signature နဲ့ manifest ပါ; tag CI 22/22; `self_hosted=false`; B4 က acceptance-contract scope အတွင်း partial ပဲ)။ `http_serve` က v2.15.0 ထဲ ပါလာပြီ (dev server, sequential, TLS မပါ)။ Registry live: **79 packages**, `web` **0.3.0** နဲ့ `auth` **0.2.0** (နှစ်ခုလုံး Zepa >=2.15.0 လို; argon2id, legacy iterated-SHA-256 hash က login မှာ upgrade ဖြစ်), ကျန်တာ 0.1.0, signing ကျန်သေး (checksum-only)။ SQLite တကယ် run ရပြီး postgres/mysql/redis/mongodb က builder/protocol-ready အဆင့်၊ TCP driver လိုသေးတယ်; Inertia adapter verification ကျန်သေးတယ်။

**Seed-built release (အမှန်၊ 2027-01-02):** v2.15.0 နောက်ပိုင်း master က release workflow က shipped binary ကို seed ကနေ build တယ် (seed1 Python-host bootstrap၊ seed2 Zepa-compiled shipped binary၊ seed3 fixpoint check; release build မှာ cargo မပါ၊ Rust fallback တိတ်တိတ်မရှိ)၊ Rust reference နဲ့ 73-case seed CLI parity gate က စောင့်ကြည့်တယ်။ CI #1480 က 16 passed / 0 failed / 1 skipped၊ Windows seed parity ပါတယ်; Linux parity က 41 exact match / 32 declared divergence / 0 failed။ `self_hosted=false` အတိုင်းပဲ: v2.15.0 ကိုယ်တိုင်က Rust reference build ဖြစ်ပြီး flip က ပထမဆုံး seed-built tag release နဲ့ Linux/Windows/macOS downloaded-asset smoke ကို စောင့်ရမယ် (macOS seed leg မပြေးရသေး)။ Declared divergence တွေ ကျန်သေးတယ်၊ seed `check <file>` က frontend-only ဖြစ်တာအပါအဝင်။

## ဆက်စပ်တာ

- Language: [hidecard/zepa](https://github.com/hidecard/zepa)
- Zepa Web framework: [ZepaLang-Dev/zepa-web](https://github.com/ZepaLang-Dev/zepa-web)
- Zepa Web docs repo: [ZepaLang-Dev/zepa-web-docs](https://github.com/ZepaLang-Dev/zepa-web-docs)
  (live: https://zepalang-dev.github.io/zepa-web-docs/site/)
- Playground: [Zepa Studio](https://zepalang-dev.github.io/zepa-studio/)
  (registry entry 88 ခု (79 packages, `web` 0.3.0, `auth` 0.2.0), example 18 ခု, WASM v2.14.0 pin)
- Agent Skills + MCP: [ZepaLang-Dev/zepa-skills](https://github.com/ZepaLang-Dev/zepa-skills)
  (v0.3.1)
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
