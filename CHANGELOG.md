# Changelog

All notable changes to `rss-gen` are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and this project
adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.0.15](https://github.com/sebastienrousseau/rssgen/compare/v0.0.14...v0.0.15) - 2026-12-09

### Documentation

- *(changelog)* date the 0.0.14 section

### Fixed

- *(deps)* pin oxml to =0.0.22 for two advisories

### Security

- **`oxml` is pinned to `=0.0.22`** (from `0.0.13`), so no version
  affected by these advisories resolves:
  - [GHSA-ccjf-58vf-f66c](https://github.com/sebastienrousseau/oxml/security/advisories/GHSA-ccjf-58vf-f66c):
    entity references in `<!ATTLIST>` defaults could make the parser
    spend unbounded time (fixed in oxml 0.0.21).
  - [GHSA-jxm2-mmgm-ggm5](https://github.com/sebastienrousseau/oxml/security/advisories/GHSA-jxm2-mmgm-ggm5):
    the streaming reader's memory grew without bound with the number
    of distinct names in a document (fixed in oxml 0.0.22).

  `parse_rss` reads untrusted feeds with oxml's streaming reader. No
  rss-gen code changes were needed.

### Dependencies

- The lockfile moves `serde_json` 1.0.150 -> 1.0.157 (RUSTSEC-2026-0649,
  RUSTSEC-2026-0650, RUSTSEC-2026-0659; dev-only, through `criterion`)
  and `serde`, `serde_core`, `serde_derive` off the yanked 1.0.229 to
  1.0.230.
- The GitHub Actions group (Dependabot #92), and the docs job's
  `pipelines` `docs.yml` is pinned by commit hash instead of `@main`.

### Changed

- **The API docs move to docs.rssgen.co**, on Cloudflare Workers instead
  of GitHub Pages, through the shared `docs.yml` with `host:
  cloudflare`. `/` and `/rss_gen` answer with a 301 to
  `/rss_gen/index.html`, every page gets security headers, a missing
  page gets a 404 status, and doc.rssgen.co answers with a 301 to the
  same path on docs.rssgen.co.

## [0.0.14] - 2026-12-06

### Added

- `parse_rss` parses Atom 1.0 (RFC 4287) feeds. It used to fail on any
  Atom document with `Unknown element: feed`. Feed `title`, `subtitle`,
  `id`, `updated`, `rights`, `generator`, `logo`, `category`,
  `author/name` and the alternate and `self` links map onto `RssData`;
  each `entry` becomes an `RssItem` with `title`, the alternate `link`,
  `id` as `guid`, `published` (or `updated`) as `pub_date`, `summary`
  (or `content`) as `description`, `author/name` and `category`.
  Extension elements are ignored. Custom handlers in `ParserConfig`
  see each Atom element as it closes. ([#85](https://github.com/sebastienrousseau/rssgen/issues/85))

### Changed

- `parse_rss` is split into smaller functions to bring it under the
  complexity ceiling; behaviour is unchanged.

### Dependencies

- `log` 0.4.34 -> 0.4.35 in the minor-and-patch group (Dependabot #83).
- The GitHub Actions group (Dependabot #84).
- `taiki-e/install-action` 2.90.2 -> 2.90.6 and `ossf/scorecard-action`
  2.5.0 -> 2.6.0 in the GitHub Actions group (Dependabot #88).
- `url` 2.5.8 -> 2.5.9 for `RUSTSEC-2026-0592` (stack overflow in
  `Url::origin()` on nested `blob:` URLs). `Cargo.toml` now requires
  `url = "2.5.9"` so no affected version can resolve.
- `rustix` 1.1.4 -> 1.1.6 (dev-only, through `tempfile`) for
  `RUSTSEC-2026-0486`.

### Tooling

- CI pins the shared `sebastienrousseau/pipelines` workflows by commit
  SHA instead of `@main`, and the CI workflow's token defaults to
  `contents: read`, with `security-events: write` only for the
  security job (OpenSSF Scorecard alerts 5, 12, 13, 14).


### Changed

- Replaced `quick-xml` with `oxml` 0.0.13 for RSS 0.90/0.91/0.92/1.0/2.0 and Atom 1.0 XML serialization, feed format detection, and streaming RSS parsing.
- **Breaking: the MSRV is now Rust 1.89.0** (was 1.88.0), one floor
  shared with the maintainer's other Rust crates. The dependencies alone
  need 1.88. `Cargo.toml`, the MSRV CI lane and the README state it.

### Dependencies

- Replaced `quick-xml` 0.41 with `oxml` 0.0.13 (`default-features = false, features = ["std"]`).
- Updated `tokio` to 1.54.1 (addresses `RUSTSEC-2026-0386`).
- The minor-and-patch dependency group and the GitHub Actions group
  (Dependabot #74, #75, #77, #79).

## [0.0.12] - 2026-10-11

### Fixed

- Prevented tracking allocator underflow and migrated to standard library LazyLock.
- Formatted LazyLock benchmark declarations.
- Allowed assert_is_empty lint for test compatibility.

## [0.0.11](https://github.com/sebastienrousseau/rssgen/compare/v0.0.10...v0.0.11) - 2026-08-10

### Dependencies

- *(deps)* `time` 0.3.54 -> 0.3.55 in the minor-and-patch group ([#55](https://github.com/sebastienrousseau/rssgen/pull/55))
- *(ci)* `dtolnay/rust-toolchain`, `Swatinem/rust-cache` v2.9.1 -> v2.9.2,
  `taiki-e/install-action`, and `github/codeql-action/upload-sarif`
  v4.37.4 -> v4.37.6 ([#54](https://github.com/sebastienrousseau/rssgen/pull/54))

## [0.0.10](https://github.com/sebastienrousseau/rssgen/compare/v0.0.9...v0.0.10) - 2026-08-08

Version-only release; no source or dependency changes. Recorded here
because the release shipped to crates.io without a changelog entry.

## [0.0.9](https://github.com/sebastienrousseau/rssgen/compare/v0.0.8...v0.0.9) - 2026-08-05

### Dependencies

- *(deps)* consolidate dependency updates for v0.0.9 ([#51](https://github.com/sebastienrousseau/rssgen/pull/51))

## [0.0.8] - 2026-07-24

## [0.0.6](https://github.com/sebastienrousseau/rssgen/compare/v0.0.5...v0.0.6) - 2026-06-28

### Added

- *(atom)* add Atom 1.0 feed generation, validation, format detection (closes #24)

### Dependencies

- *(deps)* bump time from 0.3.49 to 0.3.51

### Documentation

- *(readme)* full review against noyalib reference style + cloudcdn.pro logo swap

### Fixed

- *(v0.0.6)* close 5 spec/correctness bugs + drop dead deps
- context-prefixed validation errors + relative item links ([#34](https://github.com/sebastienrousseau/rssgen/pull/34))

### Tooling

- *(msrv)* bump floor from 1.85.0 to 1.88.0 to match transitive deps
- *(v0.0.6)* unblock MSRV + Miri + codecov gates on PR #35

### Added

- **Atom 1.0 feed format support** (closes #24). A new `atom` module
  provides `AtomFeed`, `AtomEntry`, `AtomPerson`, `AtomLink`, and the
  `generate_atom` serializer, covering RFC 4287 required elements
  (`id`, `title`, `updated` at both feed and entry level), feed-level
  vs entry-level author resolution, media enclosures via
  `<link rel="enclosure" type="..." length="...">`, plain-text and
  HTML payloads for `<summary>` / `<content>`, multiple authors and
  contributors, categories, `xml:lang`, icon/logo/rights/subtitle, and
  RFC 3339 timestamp validation. Validation errors carry `feed.` and
  `entry.<idx>.` context prefixes, matching the contextual error work
  done for the RSS path in issue #34.
- **Format auto-detection** via `detect_feed_format(&str) -> FeedFormat`
  for dispatching between RSS (`<rss>` / `<rdf:RDF>`) and Atom inputs
  without parsing the full document.
- Re-exports added to the crate root and prelude: `generate_atom`,
  `AtomFeed`, `AtomEntry`, `AtomLink`, `AtomPerson`, `AtomTextType`,
  `FeedFormat`, `detect_feed_format`.

### Fixed

- **Validation error messages now carry context prefixes** (closes
  #34). Channel-level errors are prefixed with `channel.` and
  item-level errors with `item.`, replacing the previous bare
  `Link is missing` / `Title is missing` strings that gave downstream
  tooling no way to distinguish where the failure occurred.
- **Relative item links are now accepted** per RSS 2.0 §5.7 via a new
  `validate_link_field` helper. Absolute URLs, root-relative paths
  (`/tags/`), and bare paths (`articles/foo.html`) all validate;
  whitespace, control characters, and empty strings are still
  rejected. Channel-level `link` retains its absolute-URL strictness
  as the spec requires.
- **`RssFeedValidator::parse_date` is no longer GMT-only** (P0). The
  pre-v0.0.6 implementation hard-required a literal `" GMT"` suffix
  and rejected every spec-compliant feed produced outside of GMT
  (`+0000`, `+0530`, `EST`, …). It now delegates to
  `data::parse_date`, which accepts the full RFC 2822 timezone
  grammar plus ISO 8601 — staying aligned with the channel-level
  path used by `generate_rss`.
- **`RssFeedValidator::validate_structure` no longer rejects empty
  or relative item links** (P0). RSS 2.0 §5.7 explicitly allows
  items to ship without a `<link>` so long as they carry a `<title>`
  or `<description>`. The structural pass now skips empty item
  links and delegates populated ones to `validate_link_field`,
  matching `RssData::validate`. Pre-v0.0.6 the validator unconditionally
  fed every item link to `Url::parse`, so feeds with description-only
  items always failed.

### Changed

- **`RssError::ValidationErrors` now carries `Vec<ValidationError>`
  rather than `Vec<String>`.** Each entry exposes structured
  `field` (a dotted path: `channel.title`, `item.0.link`, `feed.id`,
  `entry.2.updated`) and `message` properties so callers (CI gates,
  IDE integrations, JSON error responses) can dispatch on `field`
  without parsing strings. `Display` writes the bare `message`, so
  `e.to_string()` keeps the pre-v0.0.6 string format and
  `errors.iter().any(|e| e.to_string() == "channel.title is missing")`
  still works. `ValidationError` is now re-exported from the crate
  root and prelude.
- Date stack consolidated on `time`: dropped the `dtt` dependency
  (was `0.0.x`, no SemVer stability) and removed `commons`
  (euxis-commons) which was declared but never used in `src/`.
  `parse_date` / `RssItem::pub_date_parsed` now return
  `time::OffsetDateTime` directly rather than a `dtt::DateTime`
  UTC sentinel — callers see the actual parsed offset.
- Dropped the unused `serde_json` runtime dependency (it was never
  imported under `src/`).
- Removed the no-op `async = []` feature flag from `Cargo.toml`;
  it gated zero `#[cfg]` code paths. A real Tokio / async-write
  integration will return behind a properly wired flag in a
  follow-up release.
- Bumped `time` from `0.3.49` to `0.3.51` (supersedes Dependabot PR
  #33). `0.3.50` added the `Timestamp` type and improved RFC 2822 /
  ISO 8601 parsing/formatting throughput; `0.3.51` is the build-fix
  for the macros-feature regression in `0.3.50`. No API changes
  affecting `rss-gen`.
- **MSRV bumped from `1.79.0` to `1.88.0`.** The effective floor
  through current crates.io is 1.88: `time 0.3.51` and
  `time-core 0.1.9` declare `rust-version = "1.88"`, the `icu_*`
  chain (transitives of `url`/`idna`) and `criterion 0.8.2`
  declare 1.86, and the lowest version that satisfies every
  transitive is 1.88.0. CI now pins a dedicated MSRV lane to
  this floor so future dep updates can't silently push the
  effective MSRV without anyone noticing.

### Performance

- Stress benchmark added (`examples/stress_huge_feed`): 50 000-item
  RSS 2.0 emit runs in ~15 ms (14 MiB output) and 50 000-entry
  Atom 1.0 emit in ~114 ms (8.7 MiB output) on an M-series Mac in
  release mode — both well under the < 1 s / generate budget.
  `detect_feed_format` classifies a 23 MiB combined payload in
  ~7 µs.

### Tooling

- Examples: `examples/example_atom.rs`,
  `examples/example_detect.rs`, and
  `examples/example_validation_errors.rs` cover Atom 1.0 emit
  (multi-author, contributor, enclosure, HTML content), root-element
  classification, and structured validation diagnostics.
- Benchmarks: `benches/criterion.rs` extended with `Generate Atom`,
  `Detect feed format`, and `Validate` groups in addition to the
  existing `Generate RSS` / `Parse RSS` coverage.

## [0.0.5] - 2026-06-21

### Added

- CI: unified `.github/workflows/ci.yml` that delegates to the
  `sebastienrousseau/pipelines` reusable workflows (`rust-ci.yml`,
  `security.yml`, `docs.yml`), replacing the previous fan-out of
  `audit`, `check`, `coverage`, `document`, `lint`, `release`, and
  `test` workflows.
- `.github/labeler.yml` for automatic PR labelling.
- Dependabot `minor-and-patch` group rule for cargo updates, keeping
  weekly noise low.
- Expanded test coverage in `data`, `error`, `generator`, `parser`,
  and `validator`: size-limit checks, builder-field coverage, item
  field setters, version-specific validation, GMT-suffix date
  parsing, and assorted edge cases.

### Changed

- Bumped MSRV from **1.68.0** to **1.79.0** to accommodate
  `quick-xml 0.40`.
- Updated `quick-xml` requirement from `0.39` to `0.40` (adds UTF-16
  and ISO-2022-JP decoding via `DecodingReader`, normalised XML 1.0
  EOL handling, attribute normalisation APIs). Supersedes
  Dependabot PR #28.
- Updated `criterion` dev-dependency to `0.8` (previously bumped to
  `0.8` in tree). Supersedes Dependabot PR #22.
- Refactored CI: GitHub Actions Dependabot PRs for
  `actions/upload-artifact` (#25), `actions/download-artifact` (#26),
  `codecov/codecov-action` (#27), and `peaceiris/actions-gh-pages`
  (#29) are obsolete; the actions they target no longer exist in the
  consolidated workflow.

### Fixed

- `validator::parse_date`: removed a redundant
  `date.offset = time::UtcOffset::UTC;` write that broke against
  `dtt 0.0.10` (the `DateTime` parsed from a stripped GMT suffix is
  already UTC; the field was no longer writable on the new type).
- `README.md` usage example now matches the current `RssData::new`
  signature (`Option<RssVersion>`) and uses `generate_rss` instead of
  the removed `.build()` / `.to_xml()` methods. This unblocks the
  doctest that runs via `#![doc = include_str!("../README.md")]`.

### Notes

- Lib test suite: **163 tests passing**; doctests: **8 passing**.
- `cargo update` bumps a wide set of transitive crates (notably
  `tokio`, `wasm-bindgen`, `web-sys`, `zerocopy`) — no behaviour
  change observed.
- Coverage failure on Dependabot PR #29 was caused by the legacy
  `coverage.yml` using deprecated `-Zprofile` plus
  `actions-rs/cargo@v1`; it disappears with the unified CI pipeline.

[0.0.5]: https://github.com/sebastienrousseau/rssgen/releases/tag/v0.0.5
