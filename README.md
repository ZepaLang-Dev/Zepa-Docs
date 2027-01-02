# Zepa Docs

Documentation for the **Zepa programming language**, in English
and Myanmar. Live: https://zepalang-dev.github.io/Zepa-Docs/

Language repo: [hidecard/zepa](https://github.com/hidecard/zepa)
· Org: [ZepaLang-Dev](https://github.com/ZepaLang-Dev)

## What's in this repo

- `docs/en/` — 23 lessons in English (`01-install.md` …
  `23-agent-examples.md`, plus an index `README.md`)
- `docs/mm/` — the same 23 lessons in Myanmar
- `site/` — the static site served at the live URL above
  (GitHub Pages, no build step): `site/en/` and `site/mm/`
  lesson pages, `site/index.html` home page
- `site/web/` — Zepa Web documentation under
  https://zepalang-dev.github.io/Zepa-Docs/web/
  (`site/web/en/` 16 pages, `site/web/my/` 16 pages)
- `docs/SDKS_EN.md` / `docs/SDKS_MM.md` — SDK install guide
- `docs/FLOW-FINAL-DETAILED.md` / `_MM.md`, `docs/FLOW-V2.3.md`,
  `docs/FRONTEND-INTEGRATION.md`, `docs/HTTP_SERVE.md` — Zepa
  Web design documents (historical; see the dated status note
  at the top of each)
- `tools/build_site.py` — site build helper
- `index.html` — redirects to `site/`; `404.html` — not-found page

## Status

Honest status (2027-01-02): Zepa **v2.15.0** is Latest (Linux + Windows + macOS arm64 binaries, with .sha256/.asc signatures and a manifest; tag CI 22/22; `self_hosted=false`; B4 partial in acceptance-contract scope). `http_serve` ships in v2.15.0 (dev server, sequential, no TLS). Registry live: **79 packages**, `web` **0.3.0** and `auth` **0.2.0** (both need Zepa >=2.15.0; argon2id, legacy iterated-SHA-256 hashes upgrade on login), others 0.1.0, signing pending (checksum-only). SQLite runs; postgres/mysql/redis/mongodb are builder/protocol-ready and need a TCP driver; Inertia adapter verification is pending.

**Seed-built release (honest, 2027-01-02):** after v2.15.0, the release workflow on master builds the shipped binary from seed (seed1 Python-host bootstrap, seed2 Zepa-compiled shipped binary, seed3 fixpoint check; no cargo in the release build, no silent Rust fallback), gated by a 73-case seed CLI parity gate against the Rust reference. CI #1480 passed 16/0 with 1 skipped, including Windows seed parity; Linux parity is 41 exact match / 32 declared divergences / 0 failed. `self_hosted=false` still stands: v2.15.0 itself is the Rust reference build, and the flip waits for the first seed-built tag release plus downloaded-asset smoke on Linux, Windows and macOS (the macOS seed leg has not run yet). Declared divergences remain, including seed `check <file>` being frontend-only.

## Related

- Language: [hidecard/zepa](https://github.com/hidecard/zepa)
- Zepa Web framework: [ZepaLang-Dev/zepa-web](https://github.com/ZepaLang-Dev/zepa-web)
- Zepa Web docs repo: [ZepaLang-Dev/zepa-web-docs](https://github.com/ZepaLang-Dev/zepa-web-docs)
  (live: https://zepalang-dev.github.io/zepa-web-docs/site/)
- Playground: [Zepa Studio](https://zepalang-dev.github.io/zepa-studio/)
  (88 registry entries (79 packages, `web` 0.3.0, `auth` 0.2.0), 18 examples, WASM pinned v2.15.0)
- Agent Skills + MCP: [ZepaLang-Dev/zepa-skills](https://github.com/ZepaLang-Dev/zepa-skills)
  (v0.3.1)
- Org: [ZepaLang-Dev](https://github.com/ZepaLang-Dev)

## AI agents

Teach Claude Code, Codex or Cursor real Zepa with [zepa-skills](https://github.com/ZepaLang-Dev/zepa-skills) — Agent Skills + an MCP server, verified by the compiler. Install: clone that repo and copy its `skills/` folders into your agent's skills directory; see its README for Claude Code / Codex / Cursor setup and MCP configuration.

MIT. Topics: zepa, programming-language, docs.
