# 13. Specification and Status

This final lesson teaches you to *judge claims about* Zepa — including
ours. A specification says what the language promises; evidence shows how
much is currently proven, versus planned, partial, or merely prepared.

## 13.1 Key terms

| Term | Meaning |
|---|---|
| Acceptance contract | Behaviours a release must demonstrate |
| B4 partial | v2.15.0 status: Latest, Linux+Windows+macOS arm64 — partial within its acceptance-contract scope, not beyond it |
| Parser | Turns source text into a structured program |
| Type checking | Rejects kind mismatches before running |
| Typed IR | Typed intermediate representation before execution |
| VM | The virtual machine that executes lowered programs |
| Builtins | Functions/statements provided by the language itself |
| Lowering | Translating the checked program to VM form |
| Seed evidence | Genuine Zepa-produced seed results used as proof |
| `self_hosted=false` | Zepa does not yet build itself; the shipped CLI is the Rust reference |

## 13.2 What is proven (measured set)


- **B4 partial, acceptance-contract scope (Linux+Windows+macOS arm64).** The measured set satisfied the contract
  it was measured against — not every program or future feature.
- **VM 66/66.** All 66 virtual-machine cases in the measured set passed.
- **Builtins 31/31.** All 31 measured builtins behaved as specified.
- **Lowering 1,263.** The lowering gate covers 1,263 fixtures/cases.
- **Genuine seed evidence in the measured set (Linux, Windows, and macOS)** — produced by
  Zepa itself, not relabelled reference output.

The surface taught in lessons 1–12 is the surface that was measured.

## 13.3 What is partial or pending


- **Parser, type checking, and typed IR are partial.** Some valid-looking
  programs may be rejected. Annotate boundaries and simplify shapes that
  hit limits (lesson 5).
- **The shipped CLI is the Rust reference** (`self_hosted=false`). Zepa
  building itself is a goal, not a current fact.
- **Native binaries are published for Linux+Windows+macOS arm64** in v2.15.0 Latest (per-archive SHA-256 checksums, .sha256/.asc signatures and a manifest; tag CI 22/22; no Intel Mac x64 binary). Build from source if your platform has no asset.
- **`zepa check --json` schema v1 is prepared**, not claimed as a shipped,
  stable interface. Tooling should not depend on its exact shape yet.
- **Package and CLI gaps remain** (lessons 11–12): validation-only `zepa build` with
  no artifact and `zepa init` naming new projects `hello-zepa`. (Resolver backtracking, correct `ZEPA_OFFLINE=0` parsing, and `zepa remove`/`zepa clean` shipped in v2.13.0; the registry lists 79 packages including `web` 0.3.0 and `auth` 0.2.0, with maintainer signing pending.)

## 13.4 Step by step: checking a claim yourself

**Step 1 — version first.**

```bash
zepa version
```


**Step 2 — environment.**

```bash
zepa doctor
```

**Step 3 — a small end-to-end proof.** Create `main.zp`:

```zepa
fn add(a, b):
    return a + b

assert(add(2, 3) == 5, "add(2, 3) must be 5")
say "spec smoke test passed"
```

**Step 4 — check, test, run.**

```bash
zepa check
zepa test
zepa run main.zp
```

Expected final output:

```text
spec smoke test passed
```

You have verified a slice of the claim on your own machine — worth more
than any badge.

## 13.5 Common mistakes

- **Reading "B4" as "finished":** the current status is B4 partial (Linux+Windows+macOS arm64) within the
  acceptance-contract scope. Partial areas above remain partial.
- **Calling Zepa self-hosted:** `self_hosted=false`; the shipped CLI is the
  Rust reference.
- **Assuming a native asset exists for your platform:** v2.15.0 binaries cover Linux, Windows and macOS arm64 (no Intel Mac x64 binary) — build from source when needed.
- **Building tooling on `check --json`:** schema v1 is prepared, not a
  shipped stable contract.
- **Quoting the numbers without scope:** "66/66" means the measured VM set,
  not all possible programs. Keep the scope attached to the number.

## 13.6 Exercise / checklist

1. Run `zepa version` and `zepa doctor`; record both.
2. Run the smoke test above; then break the assertion on purpose and watch
   it fail, proving the check is real.
3. Write three sentences about Zepa for a friend: one proven strength with
   its scope, one partial area, one pending item. If a sentence has no
   scope, rewrite it.
4. Checklist before adopting a feature: Is it in the taught surface? Is it
   measured, partial, prepared, or planned? What is my fallback?

## 13.7 Summary

- v2.15.0 is B4 partial (Linux+Windows+macOS arm64) within its acceptance-contract scope; the measured set is VM 66/66,
  builtins 31/31, lowering 1,263, with genuine seed evidence in that measured set.
- Parser, type checking, and typed IR are partial; the shipped CLI is the
  Rust reference (`self_hosted=false`); v2.15.0 Latest binaries cover Linux+Windows+macOS arm64 (.sha256/.asc signatures + manifest, tag CI 22/22); `check --json` schema v1 is prepared, not shipped-stable.
- Trust is a scope plus evidence. Keep both attached to every claim.

← Previous: [12. CLI](12-cli.md) · Next: back to [1. Install](01-install.md) →

---

> **Honesty footer — Zepa v2.15.0.** B4 partial (Linux+Windows+macOS arm64) within its
> acceptance-contract scope only; parser, type checking, and typed IR are
> still partial. The shipped CLI is the Rust reference implementation
> (`self_hosted=false`), and v2.15.0 Latest Linux+Windows+macOS arm64 binaries are published with
> per-archive SHA-256 checksums, .sha256/.asc signatures and a manifest
> (tag CI 22/22). A
> `zepa check --json` schema v1 is prepared; do not treat it as a shipped,
> stable interface yet.
