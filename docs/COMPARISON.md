<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Comparison with other Rust feed crates

How rss-gen compares with the three most-downloaded Rust crates for
RSS and Atom. Every cell below comes from the source named for it; a
cell that was not checked says so rather than guessing.

## Sources

Checked on 2026-12-09:

- **Download counts, latest versions and descriptions** from the
  crates.io API (`https://crates.io/api/v1/crates/<name>`).
- **Supported formats** from each crate's own README, as published in
  the `.crate` archive of the version named.
- **`unsafe` and `rust-version`** from that archive's `src/` and
  `Cargo.toml`: a search for the `unsafe` keyword and for a
  `forbid(unsafe_code)` attribute. Dependencies (such as `quick-xml`)
  were not inspected.
- **rss-gen** from this repository at the 0.0.15 release.

## Matrix

| | `rss-gen` 0.0.15 | `rss` 2.1.2 | `atom_syndication` 0.12.10 | `feed-rs` 3.1.0 |
| :--- | :---: | :---: | :---: | :---: |
| Read RSS 0.90, 0.91, 0.92, 1.0, 2.0 | Yes | Yes | No | Yes |
| Write RSS 2.0 | Yes | Yes | No | No |
| Write RSS 0.90, 0.91, 0.92, 1.0 | Yes | No (README: "Writing support is limited to RSS 2.0") | No | No |
| Read Atom 1.0 | Yes, into the RSS data model | No (the `atom` feature covers `atom:` elements inside RSS) | Yes | Yes |
| Write Atom 1.0 | Yes | No | Yes | No |
| JSON Feed | No | No | No | Read only |
| Typed extensions (iTunes, Dublin Core, ...) | No; custom element handlers when parsing | iTunes, Dublin Core, Syndication | Extension elements, untyped | iTunes, Dublin Core, Media RSS (README) |
| Validation | Built in: the whole feed on `generate_atom`, the channel on `generate_rss`, items through `RssItem::validate` or `validate_rss_feed` | Optional `validation` feature | Not checked | Not checked |
| Feed-format detection without a full parse | `detect_feed_format` | No | No | Not checked |
| XML backend | `oxml` 0.0.22 | `quick-xml` 0.41 | `quick-xml` 0.41 | `quick-xml` 0.42 |
| `unsafe` in the crate's own source | Forbidden (`#![forbid(unsafe_code)]`) | None found, not forbidden | None found, not forbidden | Forbidden (`#![forbid(unsafe_code)]`) |
| Declared `rust-version` | 1.89.0 | Not declared | 1.83 | Not declared |
| crates.io downloads (all time) | 28,789 | 5,393,059 | 3,710,865 | 2,905,697 |

## Reading the matrix

- **`rss` and `atom_syndication`** are the established pair from the
  rust-syndication project: one crate per format, millions of
  downloads, typed extension modules. Choose them when you need typed
  iTunes or Dublin Core fields, or the widest adoption.
- **`feed-rs`** is a reader: one model for Atom, every RSS version and
  JSON Feed. It does not write feeds. Choose it for an aggregator that
  only consumes feeds, especially JSON Feed.
- **rss-gen** is a writer first: one builder for every RSS version
  plus Atom 1.0, with field-named validation errors and a parser that
  reads its own output back. Choose it for a site generator or service
  that publishes feeds.

Benchmarks against these crates have **not been measured**; see
[`BENCHMARKS.md`](BENCHMARKS.md) for rss-gen's own numbers.
