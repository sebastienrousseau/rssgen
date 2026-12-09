<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Policies

## Minimum supported Rust version

The floor is **Rust 1.89.0**, set by `rust-version` in `Cargo.toml`
and checked by the `MSRV (1.89.0)` job in `.github/workflows/ci.yml`,
which runs `cargo +1.89.0 check --workspace --all-features --tests
--benches --examples` on every CI run (pushes to `main` and `feat/**`,
and every pull request).

- 1.89.0 is one floor shared with the maintainer's other Rust crates.
  The dependencies alone need 1.88: `time` 0.3.51 and `time-core`
  0.1.9 declare `rust-version = "1.88"`.
- The floor may rise in any `0.0.x` release, and only when a dependency
  or a language feature needs it. The release's `CHANGELOG.md` entry
  names the new floor and the reason, and `rust-version`, the CI job
  and the README move in the same commit.
- No Linux distribution's packaged toolchain is promised to build
  rss-gen. That claim will be made only with a table that maps distro
  toolchains to the floor.

## Versioning

Every release moves the patch number by one (`0.0.14`, `0.0.15`, ...)
through a release pull request. Until `0.1.0`, any release may change
any public API; `CHANGELOG.md` says what changed, and a large break
gets a migration guide (for example
[`MIGRATION-0.0.5-to-0.0.6.md`](MIGRATION-0.0.5-to-0.0.6.md)).

## Output stability

The XML that `generate_rss` and `generate_atom` produce is part of the
public contract. A change to it (element order, escaping, namespace
declarations, whitespace, the XML declaration) is a breaking change
even when no function signature moves, and is listed under its own
heading in `CHANGELOG.md`.

## Deprecation

- **Until `0.1.0`**, no deprecation window is promised: an item may be
  removed in the next release, and the changelog says so.
- **From `0.1.0`**, an item to be removed is first marked
  `#[deprecated]`, naming its replacement, and keeps working for at
  least one minor release.

## Support

Only the latest release on crates.io receives fixes, security fixes
included. See [`.github/SECURITY.md`](../.github/SECURITY.md).
