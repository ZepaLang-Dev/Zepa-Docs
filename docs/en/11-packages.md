# 11. Packages

A manifest names the project and records what it depends on. In Zepa that
is `zepa.toml`; the exact resolved dependency set goes in `zepa.lock`. This
lesson also states the package gaps honestly.

## 11.1 Commands

| Command | What it does |
|---|---|
| `zepa init` | Create a new project skeleton, including `zepa.toml` |
| `zepa add <package>` | Add a dependency to the project |
| `zepa lock` | Resolve dependencies and write/update `zepa.lock` |
| `zepa check` | Check the project, using the manifest |
| `zepa test` | Run the project tests |
| `zepa run main.zp` | Run the entry file |

## 11.2 Step by step

**Step 1 — initialise.** In an empty folder:

```bash
zepa init
```

Known quirk: the generated project name is `hello-zepa`. That is a template
default, not your project's real name — edit it in the next step.

**Step 2 — name your project.** Open `zepa.toml` and set the package name:

```toml
[package]
name = "my-project"
```

Keep `name` short, lowercase, and stable — renaming later breaks records
that referred to the old name.

**Step 3 — add a dependency** when you need one:

```bash
zepa add <package>
```

Adding records your *intent*: "this project wants that package."

**Step 4 — lock.** Resolution turns intent into an exact, reproducible set:

```bash
zepa lock
```

This writes `zepa.lock`. It is deterministic: the same manifest and
available versions produce the same lockfile, byte for byte, so nobody
silently drifts to newer versions. Commit it alongside `zepa.toml`.

**Step 5 — verify.** Run `zepa check`, then `zepa test`, then
`zepa run main.zp`. If all three pass, the manifest, lockfile, and code agree.

## 11.3 Manifest versus lockfile

`zepa.toml` is what you asked for; `zepa.lock` is exactly what was resolved.
Edit the manifest by hand; regenerate the lockfile with `zepa lock` and
review the difference before committing.

## 11.4 Known gaps — read before depending on packages


- **Resolver backtracking, correct `ZEPA_OFFLINE=0` parsing, and
  `zepa remove`/`zepa clean` shipped in v2.13.0** (see 11.8). Older lessons
  describing a greedy resolver, the offline-flag bug, or missing
  remove/clean describe pre-v2.13.0 builds.
- **`zepa build` is validation-only.** It checks the project but produces no
  artifact — no binary, no bundle. Do not script a release around a build
  output that is not created.
- **`zepa init` names the project `hello-zepa`.** Rename it in `zepa.toml`
  immediately, before anything records the template name.

## 11.5 Common mistakes

- **Committing `zepa.toml` but not `zepa.lock`:** teammates then resolve
  possibly different versions. Commit both.
- **Hand-editing `zepa.lock`:** the next `zepa lock` overwrites your edit, and
  determinism is lost. Change the manifest; regenerate the lock.
- **Assuming `zepa build` produced something:** it validated only. Check for
  the artifact before announcing a release.
- **Leaving the name as `hello-zepa`:** every later record inherits the
  template name.
- **Scripting `zepa remove` / `zepa clean` on a pre-v2.13.0 build:** they shipped in v2.13.0; older binaries will fail.

## 11.6 Exercise / checklist

1. Run `zepa init` in a scratch folder, rename `hello-zepa` in `zepa.toml`,
   and run `zepa check`.
2. Run `zepa lock` twice without changing anything; confirm `zepa.lock` is
   identical both times.
3. Checklist for a shareable project: real `[package]` name, `zepa.toml` and
   `zepa.lock` committed together, `zepa check` and `zepa test` passing, no
   script depending on a `build` artifact.

## 11.7 Summary

- `zepa.toml` names the project (`[package]` / `name`) and records intent;
  `zepa.lock` records the exact resolved set, deterministically.
- Workflow: `zepa init` → rename → `zepa add` → `zepa lock` → check/test/run.
- Current gaps: validation-only `zepa build` and the `hello-zepa` template name. (Backtracking, `ZEPA_OFFLINE=0` parsing, and `remove`/`clean` shipped in v2.13.0.)

## 11.8 The package registry (current status)

The static registry is live at
[https://zepalang-dev.github.io/zepa-packages/index.json](https://zepalang-dev.github.io/zepa-packages/index.json)
(repo: [ZepaLang-Dev/zepa-packages](https://github.com/ZepaLang-Dev/zepa-packages)).
The live index currently lists **79 packages**, including `web` **0.3.0** and `auth` **0.2.0** (others 0.1.0); maintainer signing is still pending (see honest limits below). Examples from the index (`sqlite`/`jwt` use guest `db_*`/`crypto` and work with the released binary, e.g. `zepa add sqlite`), SHA-256-checksummed:

| Package | What it does |
|---|---|
| `test` | Assertion helpers and a small case runner for Zepa tests |
| `json` | JSON helpers: safe decode, dotted path lookup, merge, pretty print |
| `log` | Leveled structured logging in text and JSON lines |
| `sqlite` | Guest `db_*` SQLite helpers (v2.13.0+) |
| `jwt` | Guest `crypto` JWT helpers (v2.13.0+) |

Templates index:
https://zepalang-dev.github.io/zepa-packages/templates/index.json
(`hello`, `cli`, `api`, `library`).

Honest limits today: the index is checksum-verified; maintainer signing
(`index.json.asc`) is pending, so signature verification is not claimed. A listing is not a guarantee that every package is feature-complete — many are pure/builder helpers rather than device/network integrations.
`zepa search` / `info` / `add` (resolve + lock + install with a permission
prompt) / `remove` / `clean` / `publish --dry-run`, plus `.pkg` extraction and
import resolution shipped in **v2.13.0** (2026-12-26), together with
resolver backtracking and correct `ZEPA_OFFLINE=0` parsing. With the
current binary: `zepa search json`, `zepa add json`, `zepa add sqlite`.

← Previous: [10. Testing](10-testing.md) · Next: [12. CLI](12-cli.md) →

---

> **Honesty footer — Zepa v2.15.0.** B4 partial (Linux+Windows+macOS arm64) within its
> acceptance-contract scope only; parser, type checking, and typed IR are
> still partial. The shipped CLI is the Rust reference implementation
> (`self_hosted=false`), and v2.15.0 Latest Linux+Windows+macOS arm64 binaries are published with
> per-archive SHA-256 checksums, .sha256/.asc signatures and a manifest
> (tag CI 22/22). A
> `zepa check --json` schema v1 is prepared; do not treat it as a shipped,
> stable interface yet.
