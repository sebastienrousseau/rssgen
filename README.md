<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

<p align="center">
  <img src="https://cloudcdn.pro/rssgen/v1/logos/rssgen.svg" alt="RSS Gen logo" width="128" />
</p>

<h1 align="center">rss-gen</h1>

<p align="center">
  An RSS and Atom 1.0 syndication library for Rust: generate, parse and
  validate feeds in every RSS version from 0.90 to 2.0 and in Atom 1.0,
  with no unsafe code.
</p>

<p align="center">
  <a href="https://github.com/sebastienrousseau/rssgen/actions"><img src="https://img.shields.io/github/actions/workflow/status/sebastienrousseau/rssgen/ci.yml?style=for-the-badge&logo=github" alt="Build" height="28" /></a>
  <a href="https://crates.io/crates/rss-gen"><img src="https://img.shields.io/crates/v/rss-gen.svg?style=for-the-badge&color=fc8d62&logo=rust" alt="Crates.io" height="28" /></a>
  <a href="https://docs.rs/rss-gen"><img src="https://img.shields.io/badge/docs.rs-rss--gen-66c2a5?style=for-the-badge&labelColor=555555&logo=docs.rs" alt="Docs.rs" height="28" /></a>
  <a href="https://lib.rs/crates/rss-gen"><img src="https://img.shields.io/badge/lib.rs-rss--gen-orange.svg?style=for-the-badge" alt="lib.rs" height="28" /></a>
  <a href="https://codecov.io/gh/sebastienrousseau/rssgen"><img src="https://img.shields.io/codecov/c/github/sebastienrousseau/rssgen?style=for-the-badge&logo=codecov" alt="Coverage" height="28" /></a>
  <a href="https://scorecard.dev/viewer/?uri=github.com/sebastienrousseau/rssgen"><img src="https://img.shields.io/ossf-scorecard/github.com/sebastienrousseau/rssgen?style=for-the-badge&label=OpenSSF%20Scorecard&logo=openssf" alt="OpenSSF Scorecard" height="28" /></a>
  <a href="https://github.com/sebastienrousseau/rssgen#license"><img src="https://img.shields.io/badge/license-Apache--2.0%20OR%20MIT-blue.svg?style=for-the-badge" alt="License: Apache-2.0 OR MIT" height="28" /></a>
  <a href="https://github.com/sebastienrousseau/rssgen/blob/main/docs/POLICIES.md"><img src="https://img.shields.io/badge/rust-1.89.0%2B-93450a.svg?style=for-the-badge&logo=rust" alt="Rust 1.89.0 or later" height="28" /></a>
</p>

<p align="center">
  <img src="https://cloudcdn.pro/rssgen/v1/images/demo.webp" alt="rss-gen examples running in a terminal: feed-format detection, field-named validation errors, an Atom 1.0 feed, and a 50,000-item stress run" width="100%" />
</p>

---

## Contents

**Getting started**

- [Install](#install): Cargo, source
- [Requirements](#requirements): toolchain floor, platforms
- [Quick Start](#quick-start): generate an RSS 2.0 feed in ten lines

**The rss-gen ecosystem**

- [The rss-gen ecosystem](#the-rss-gen-ecosystem): `rss-gen`, `oxml`, `staticdatagen`, `ssg`

**Library reference**

- [Capabilities at a glance](#capabilities-at-a-glance): the current surface by theme
- [Ecosystem comparison](#ecosystem-comparison): short matrix; full table at [`docs/COMPARISON.md`](https://github.com/sebastienrousseau/rssgen/blob/main/docs/COMPARISON.md)
- [Benchmarks](#benchmarks): headline numbers; full table at [`docs/BENCHMARKS.md`](https://github.com/sebastienrousseau/rssgen/blob/main/docs/BENCHMARKS.md)
- [Features](#features): RSS and Atom generation, parsing, detection, validation, modules
- [Configuration](#configuration): RSS versions, parser hooks, constants and limits
- [Examples](#examples): runnable example index

**Operational**

- [When not to use rss-gen](#when-not-to-use-rss-gen): limitations
- [Development](#development): make targets, fuzzing, CI
- [Security](#security): reporting, posture, fuzzing
- [Documentation](#documentation): all reference docs
- [Stability guarantees](#stability-guarantees): SemVer axis, output stability, minimum toolchain discipline
- [License](#license)

---

## Install

### As a Rust library

```bash
cargo add rss-gen
```

Or pin explicitly in `Cargo.toml`:

```toml
[dependencies]
rss-gen = "0.0.15"
```

rss-gen has no cargo features to choose: the whole surface is always
compiled.

### Build from source

```bash
git clone https://github.com/sebastienrousseau/rssgen.git
cd rssgen
cargo test --workspace --all-features    # 204 tests, plus the doctests
```

---

## Requirements

- **Rust 1.89.0 or later** (`rust-version` in `Cargo.toml`). The
  `MSRV (1.89.0)` CI job checks the library, tests, benches and
  examples with exactly that toolchain on every CI run.
  The dependencies alone need 1.88: `time` 0.3.51 and `time-core` 0.1.9
  declare `rust-version = "1.88"`. When and how the floor may rise is in
  [`docs/POLICIES.md`](https://github.com/sebastienrousseau/rssgen/blob/main/docs/POLICIES.md).
- **Platforms:** CI tests on Linux, macOS and Windows with stable Rust.
- **No system libraries and no I/O.** rss-gen builds and reads feeds in
  memory, as `String` and `&str`; it never opens a file or a socket.

---

## Quick Start

```rust
use rss_gen::{generate_rss, RssData, RssItem, RssVersion};

fn main() -> Result<(), rss_gen::RssError> {
    // Construct an RSS 2.0 channel via the builder API.
    let mut feed = RssData::new(Some(RssVersion::RSS2_0))
        .title("My Rust Blog")
        .link("https://example.com")
        .description("A blog about Rust");

    // Items are appended in the order they should appear.
    feed.add_item(
        RssItem::new()
            .title("Hello, world")
            .link("https://example.com/hello")
            .description("First post")
            .guid("https://example.com/hello"),
    );

    let xml = generate_rss(&feed)?;
    assert!(xml.contains(r#"<rss xmlns:atom="http://www.w3.org/2005/Atom" version="2.0">"#));
    assert!(xml.contains("<title>My Rust Blog</title>"));
    Ok(())
}
```

`generate_rss` validates the channel before it writes anything and
returns the whole document, XML declaration included, as a `String`.
The same builder writes every RSS version; [Features](#features) covers
Atom 1.0, parsing and validation.

---

## The rss-gen ecosystem

rss-gen is the feed layer of a family of static-site crates by the same
maintainer. It sits on one XML toolkit and is used by the site
generator's data pipeline.

| Component | Purpose | Use case |
| :--- | :--- | :--- |
| [`rss-gen`](https://github.com/sebastienrousseau/rssgen) | RSS 0.90 to 2.0 and Atom 1.0: generate, parse, validate | Publishing a feed from any Rust program |
| [`oxml`](https://github.com/sebastienrousseau/oxml) | XML parser, tree and serialiser with no unsafe code; rss-gen's only XML dependency, pinned to `=0.0.22` | Every byte rss-gen reads or writes goes through it |
| [`staticdatagen`](https://github.com/sebastienrousseau/staticdatagen) | Generates the structured data files of a static site (HTML, RSS feeds, sitemaps, meta tags); depends on rss-gen | The site generator's data stage |
| [`ssg`](https://github.com/sebastienrousseau/static-site-generator) | The static site generator; reaches rss-gen through `staticdatagen` | Building a whole site, feed included |

---

## Capabilities at a glance

| Area | Capability | Status |
| :--- | :--- | :--- |
| RSS generation | RSS 0.90, 0.91, 0.92, 1.0 (RDF) and 2.0 from one `RssData` builder | Available |
| Atom generation | Atom 1.0 (RFC 4287): authors, contributors, categories, links, enclosures, text and HTML content | Available |
| Parsing | RSS 0.9x, 1.0 and 2.0, and Atom 1.0 mapped onto the RSS model, through `parse_rss` | Available |
| Format detection | `detect_feed_format`: RSS, RSS 1.0 (RDF), Atom or unknown, from the first start element | Available |
| Validation | Field-named `ValidationError`s for channel, item, feed and entry fields | Available |
| Sanitisation | `sanitize_content` strips control characters and escapes markup | Available |
| Parser hooks | `ElementHandler` callbacks for elements rss-gen does not model | Available |
| Typed extensions | iTunes, Dublin Core, Media RSS as typed fields | Not here |
| JSON Feed | Reading or writing JSON Feed | Not here |

---

## Ecosystem comparison

rss-gen is a writer first: one builder for every RSS version plus Atom
1.0. The established crates split the work differently.

| Crate | Write RSS | Write Atom | Read RSS and Atom | Typed extensions | `unsafe` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`rss-gen`** 0.0.15 | 0.90 to 2.0 | Yes | Both | No | Forbidden |
| `rss` 2.1.2 | 2.0 only | No | RSS only | Yes | None found |
| `atom_syndication` 0.12.10 | No | Yes | Atom only | No | None found |
| `feed-rs` 3.1.0 | No | No | Both, plus JSON Feed | Yes | Forbidden |

From each crate's README and published source, December 2026.

See [`docs/COMPARISON.md`](https://github.com/sebastienrousseau/rssgen/blob/main/docs/COMPARISON.md) for the evidence and complete matrix.

---

## Benchmarks

Measured with Criterion (`cargo bench --bench benchmark`) and the
`stress_huge_feed` example on one machine; useful as ratios, not
absolutes.

| Scenario | Result | Environment |
| :--- | ---: | :--- |
| `generate_rss`, 1,000 items | 3.66 ms | Ryzen AI 9 HX 370, Linux, rustc 1.98.0, loaded machine |
| `parse_rss`, 1,000 items | 3.84 ms | Same |
| `generate_atom`, 1,000 entries | 2.44 ms | Same |
| `detect_feed_format`, 10-item feed | 4.65 µs | Same |
| `generate_rss`, 50,000 items (14.3 MB) | 155 to 232 ms | Same, release build, two runs |
| `generate_atom`, 50,000 entries (8.7 MB) | 113 to 167 ms | Same, release build, two runs |

See [`docs/BENCHMARKS.md`](https://github.com/sebastienrousseau/rssgen/blob/main/docs/BENCHMARKS.md) for methodology and full results.

---

## Features

| | |
| :--- | :--- |
| **RSS generation** | Author RSS 0.90, 0.91, 0.92, 1.0, and 2.0 feeds through a single `RssData` builder. RSS 2.0 emits the standard `xmlns:atom` declaration so feed readers can recognise the `<atom:link rel="self">` element on the channel. |
| **Atom 1.0 generation** | `AtomFeed` / `AtomEntry` cover RFC 4287 required elements, multi-author and contributor lists, categories, `xml:lang`, icon/logo/rights/subtitle, plain-text and HTML payloads for `<summary>` / `<content>`, and `<link rel="enclosure">` media attachments. |
| **Parsing** | `parse_rss` reads RSS 0.9x / 1.0 / 2.0 and Atom 1.0 into `RssData`. A feed written by `generate_rss` parses back with the same channel and item fields. |
| **Format detection** | `detect_feed_format` classifies a document as `Rss`, `RssRdf`, `Atom`, or `Unknown` from the first start element, without building a tree. |
| **Validation** | Required-element checks with `channel.`, `item.`, `feed.`, and `entry.<idx>.` context prefixes on every error. RFC 3339 timestamp validation for Atom; relative item links for RSS 2.0 §5.7. |
| **Sanitisation** | `sanitize_content` strips invalid XML control characters and is idempotent: running it twice does not double-encode entities. |
| **XML backend** | [`oxml`](https://crates.io/crates/oxml) 0.0.22, without its XPath engine. Output is UTF-8, well-formed, and starts with the `<?xml version="1.0" encoding="utf-8"?>` declaration. |
| **Memory safety** | `#![forbid(unsafe_code)]` at the crate root; no FFI, no raw-pointer dereferences. |
| **Lint posture** | `#![deny(clippy::all, clippy::cargo, clippy::pedantic)]` and `#![deny(missing_docs)]`: every public item is documented; every public surface passes pedantic Clippy. |
| **Test posture** | Unit tests, integration tests, doctests, property tests (`proptest`), and `cargo fuzz` targets for parsing, generation, date parsing, content sanitisation, and URL validation. |

### RSS generation

`rss-gen` covers every shipping RSS version. Pick the wire format via
`RssVersion`; the builder is the same for all of them.

```rust
use rss_gen::{generate_rss, RssData, RssItem, RssVersion};

fn main() -> Result<(), rss_gen::RssError> {
    let mut feed = RssData::new(Some(RssVersion::RSS2_0))
        .title("Engineering")
        .link("https://example.com")
        .description("Posts from the engineering team")
        .language("en-GB")
        .pub_date("Sat, 27 Jun 2026 00:00:00 GMT")
        .generator("rss-gen")
        // `atom_link` advertises the canonical feed URL via the
        // `<atom:link rel="self">` element on the channel.
        .atom_link("https://example.com/feed.xml");

    feed.add_item(
        RssItem::new()
            .title("Release notes")
            .link("https://example.com/release")
            .description("What shipped this week")
            .guid("https://example.com/release")
            .pub_date("Sat, 27 Jun 2026 00:00:00 GMT")
            .author("editor@example.com"),
    );

    let xml = generate_rss(&feed)?;
    // The emitted document is well-formed XML and includes the
    // standard atom:self link required by most feed readers.
    assert!(xml.contains(r#"<atom:link href="https://example.com/feed.xml""#));
    Ok(())
}
```

`RssVersion::{RSS0_90, RSS0_91, RSS0_92, RSS1_0, RSS2_0}` are all
supported. RSS 1.0 emits the RDF wrapper (`<rdf:RDF>`); the others
emit an `<rss>` root with the matching `version` attribute.

### Atom 1.0 generation

Atom is a sibling code path, with independent types and the same
ergonomics. RFC 4287 required elements (`id`, `title`, `updated`) are
checked at serialise time; entries inherit feed-level authors when
none are declared per-entry, per §4.1.1.

```rust
use rss_gen::{generate_atom, AtomEntry, AtomFeed};

fn main() -> Result<(), rss_gen::RssError> {
    let feed = AtomFeed::new()
        .id("https://example.com/feed")
        .title("My Atom Feed")
        .updated("2026-06-27T00:00:00Z")
        .author_name("Jane Doe")
        // Convenience: emit `<link rel="self" href="...">`.
        .self_link("https://example.com/atom.xml")
        .add_entry(
            AtomEntry::new()
                .id("https://example.com/post-1")
                .title("First Post")
                .updated("2026-06-27T00:00:00Z")
                // Plain-text summary; use `summary_html` for an
                // explicit `type="html"` payload.
                .summary("Hello, Atom"),
        );

    let xml = generate_atom(&feed)?;
    assert!(xml.contains(r#"<feed xmlns="http://www.w3.org/2005/Atom">"#));
    Ok(())
}
```

Media enclosures (podcasts, attached video) follow Atom's typed-link
model:

```rust
use rss_gen::{generate_atom, AtomEntry, AtomFeed};

fn main() -> Result<(), rss_gen::RssError> {
    let feed = AtomFeed::new()
        .id("https://example.com/podcast")
        .title("Pilot")
        .updated("2026-06-27T00:00:00Z")
        .author_name("Producer")
        .add_entry(
            AtomEntry::new()
                .id("https://example.com/ep-1")
                .title("Episode 1")
                .updated("2026-06-27T00:00:00Z")
                .summary("Pilot episode")
                // Emits <link rel="enclosure" type="audio/mpeg" length="12345678" .../>
                .add_enclosure(
                    "https://example.com/ep-1.mp3",
                    "audio/mpeg",
                    12_345_678,
                ),
        );

    let xml = generate_atom(&feed)?;
    assert!(xml.contains(r#"rel="enclosure""#));
    assert!(xml.contains(r#"type="audio/mpeg""#));
    Ok(())
}
```

### Parsing existing feeds

`parse_rss` reads any supported RSS version into the same `RssData`
struct the generator uses. It also reads Atom 1.0 feeds (a `<feed>`
root in the Atom namespace): each `<entry>` becomes an `RssItem`, `id`
maps to `guid`, `published` (or `updated`) to `pub_date`, and `summary`
(or `content`) to `description`. Elements from other namespaces are
ignored unless a [parser hook](#parser-hooks) picks them up.

```rust
use rss_gen::parse_rss;

fn main() -> Result<(), rss_gen::RssError> {
    let xml = r#"<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0">
  <channel>
    <title>Example</title>
    <link>https://example.com</link>
    <description>Sample feed</description>
    <item>
      <title>Post</title>
      <link>https://example.com/post</link>
      <description>Body</description>
    </item>
  </channel>
</rss>"#;

    let feed = parse_rss(xml, None)?;
    assert_eq!(feed.title, "Example");
    assert_eq!(feed.items.len(), 1);
    assert_eq!(feed.items[0].title, "Post");
    Ok(())
}
```

`parse_rss` does not record which RSS version it read: the returned
`RssData::version` is the default, `RSS2_0`, whatever the input root.
Use `detect_feed_format` to tell RSS 1.0 from the `<rss>` versions.

### Format auto-detection

When the caller does not know upfront whether the document is RSS or
Atom, `detect_feed_format` reads up to the root element and returns a
classifier value. It does not build a tree.

```rust
use rss_gen::{detect_feed_format, FeedFormat};

let rss_xml  = r#"<?xml version="1.0"?><rss version="2.0"><channel/></rss>"#;
let atom_xml = r#"<?xml version="1.0"?><feed xmlns="http://www.w3.org/2005/Atom"><id/></feed>"#;

assert_eq!(detect_feed_format(rss_xml),  FeedFormat::Rss);
assert_eq!(detect_feed_format(atom_xml), FeedFormat::Atom);
```

The classifier returns `FeedFormat::RssRdf` for RSS 1.0 (`<rdf:RDF>`)
and `FeedFormat::Unknown` for documents that match neither root
element, including hand-rolled `<feed>` documents that omit the Atom
namespace declaration, so a misclassified payload does not silently
flow into the Atom code path.

### Validation diagnostics

Every validation error names the field that produced it, so downstream
tools (static site generators, CI gates, IDE integrations) can point at
the offending field rather than a bare "missing field" message.

| Context | Checked by | Example error string |
| :--- | :--- | :--- |
| RSS channel | `generate_rss`, `RssData::validate` | `channel.title is missing`, `Invalid channel.link: …`, `Invalid channel.pub_date: …` |
| RSS item | `RssItem::validate`, `validator::validate_rss_feed` | `item.title is missing`, `item.link is missing`, `Invalid item.link: …` |
| Atom feed | `generate_atom`, `AtomFeed::validate` | `feed.id is missing`, `feed.updated is not a valid RFC 3339 timestamp: …` |
| Atom entry | `generate_atom`, `AtomFeed::validate` | `entry.0.author is missing (and feed has no feed-level author)`, `entry.2.updated is missing` |

`generate_rss` checks the channel only: an item missing its link or
description is written as it is. Call `RssItem::validate` on each item,
or `validator::validate_rss_feed` on the whole feed (which also flags an
empty item list, duplicate GUIDs and, for RSS 2.0, a missing
`atom:link`), when items
come from untrusted input.

```rust
use rss_gen::{generate_rss, RssData, RssError};

fn main() {
    // Channel without a title, link, or description.
    let feed = RssData::new(None);

    match generate_rss(&feed) {
        Err(RssError::ValidationErrors(errors)) => {
            // Each entry is a `ValidationError { field, message }`:
            // dispatch programmatically on `field` rather than parsing
            // strings; `Display` (`e.to_string()`) still gives the
            // bare message for human-readable output.
            assert!(errors.iter().any(|e| e.field == "channel.title"));
            assert!(errors.iter().any(|e| e.field == "channel.link"));
            assert!(errors.iter().any(|e| e.field == "channel.description"));
        }
        other => panic!("expected ValidationErrors, got {other:?}"),
    }
}
```

Item-level `link` follows RSS 2.0 §5.7: absolute URLs, root-relative
paths (`/tags/`), and bare paths (`articles/foo.html`) are all
accepted; whitespace, control characters, and empty strings are
rejected. Channel-level `link` retains absolute-URL strictness because
the spec requires it.

### `quick_rss` helper

For one-shot generation of a minimal feed, `quick_rss` validates input
bounds (length caps, URL scheme) and returns the serialised XML
directly. Useful inside `build.rs`, snippet generators, and tests.

```rust
use rss_gen::quick_rss;

fn main() -> Result<(), rss_gen::RssError> {
    let xml = quick_rss(
        "My Rust Blog",
        "https://example.com",
        "A blog about Rust",
    )?;
    assert!(xml.contains("<title>My Rust Blog</title>"));
    assert!(xml.contains("<item>")); // an example item is included
    Ok(())
}
```

### Modules

| Module | Surface |
| :--- | :--- |
| `rss_gen::atom` | `AtomFeed`, `AtomEntry`, `AtomPerson`, `AtomLink`, `AtomTextType`, `FeedFormat`, `generate_atom`, `detect_feed_format`. |
| `rss_gen::data` | `RssData`, `RssItem`, `RssVersion`, plus the `RssDataField` / `RssItemField` enums used by `set_field` / `set_item_field`. |
| `rss_gen::error` | `RssError` (the crate-wide error enum), `ValidationError`, and the `Result<T>` alias over `RssError`. |
| `rss_gen::generator` | `generate_rss`, `sanitize_content`, `write_element`: the RSS serialisation pipeline. |
| `rss_gen::parser` | `parse_rss`, `ParserConfig`, and the `ElementHandler` trait for callers that need custom-element extraction. |
| `rss_gen::validator` | `RssFeedValidator` and `validate_rss_feed`, the whole-feed checks, exposed for callers that want to validate before generating. |
| `rss_gen::macros` | Declarative macros (`macro_set_rss_data_fields!`, `macro_write_element!`, …) for terse builder code. |
| `rss_gen::prelude` | Re-exports the surface most callers need: `RssData`, `RssItem`, `RssVersion`, `AtomFeed`, `AtomEntry`, `generate_rss`, `generate_atom`, `parse_rss`, `quick_rss`, `detect_feed_format`, and the error types. |

---

## Configuration

rss-gen has no global state, no environment variables and no cargo
features. What a caller configures is passed per call.

### Output format

The wire format is the `RssVersion` given to `RssData::new`
(`RSS0_90`, `RSS0_91`, `RSS0_92`, `RSS1_0`, `RSS2_0`; `None` means
`RSS2_0`), or `generate_atom` for Atom 1.0. See
[RSS generation](#rss-generation).

### Parser hooks

`parse_rss` takes an optional `ParserConfig`. Its `custom_handlers`
are called with the name, text and attributes of each element whose
text the parser reads, including elements rss-gen does not model, such
as Dublin Core's `dc:creator`:

```rust
use rss_gen::parse_rss;
use rss_gen::parser::{ElementHandler, ParserConfig};
use std::sync::{Arc, Mutex};

/// Collects every `dc:creator` the parser sees.
#[derive(Default)]
struct Creators(Mutex<Vec<String>>);

impl ElementHandler for Creators {
    fn handle_element(
        &self,
        name: &str,
        text: &str,
        _attributes: &[(String, String)],
    ) -> rss_gen::Result<()> {
        if name == "dc:creator" {
            self.0.lock().unwrap().push(text.to_owned());
        }
        Ok(())
    }
}

fn main() -> Result<(), rss_gen::RssError> {
    let xml = r#"<?xml version="1.0"?>
<rss version="2.0" xmlns:dc="http://purl.org/dc/elements/1.1/">
  <channel>
    <title>Example</title>
    <link>https://example.com</link>
    <description>Sample feed</description>
    <item><title>Post</title><dc:creator>Jane Doe</dc:creator></item>
  </channel>
</rss>"#;

    let creators = Arc::new(Creators::default());
    let config = ParserConfig {
        custom_handlers: vec![creators.clone()],
    };
    parse_rss(xml, Some(&config))?;

    assert_eq!(*creators.0.lock().unwrap(), ["Jane Doe"]);
    Ok(())
}
```

A handler that returns an error stops the parse with that error.

### Constants and limits

`rss-gen` exposes its input bounds as `pub const` so callers can
validate ahead of time. They are fixed at compile time; each applies
only where the table says.

| Constant | Value | Enforced by |
| :--- | ---: | :--- |
| `MAX_TITLE_LENGTH` | 256 | `quick_rss` (`title`) |
| `MAX_LINK_LENGTH` | 2,048 | `quick_rss` (`link`) |
| `MAX_DESCRIPTION_LENGTH` | 100,000 | `quick_rss` (`description`) |
| `MAX_GENERAL_LENGTH` | 1,024 | `RssData::validate`, so `generate_rss` (`category`) |
| `MAX_FEED_SIZE` | 1,048,576 (1 MiB) | `RssData::validate_size`: the summed length of the channel's and every item's title, link and description |

`validator::validate_rss_feed` also rejects URLs longer than 2,000
characters. `generate_rss` does not call `validate_size`; call it
yourself before generating a feed from untrusted input.

The `VERSION` constant resolves to the crate's `CARGO_PKG_VERSION` at
compile time.

```rust
use rss_gen::{MAX_FEED_SIZE, VERSION};

assert!(VERSION.starts_with(char::is_numeric));
assert_eq!(MAX_FEED_SIZE, 1_048_576);
```

Parsing runs on oxml's streaming reader with oxml's default limits
(nesting depth, entity expansion); rss-gen does not expose a way to
change them.

---

## Examples

Every example lives in [`examples/`](https://github.com/sebastienrousseau/rssgen/tree/main/examples)
and runs with `cargo run --example <name>`.

| Example | Shows |
| :--- | :--- |
| `example_detect` | `detect_feed_format` on RSS 2.0, RSS 1.0, Atom, a `<feed>` without the Atom namespace, and non-XML input |
| `example_validation_errors` | Field-named validation errors for RSS and Atom, and the dates `parse_date` accepts |
| `example_atom` | A full Atom 1.0 feed: authors, contributors, categories, HTML content, an enclosure |
| `stress_huge_feed` | 50,000-item RSS and Atom feeds, timed per stage (run with `--release`) |
| `example` | Runs the module walk-throughs below in sequence |
| `example_data` | Building `RssData` and `RssItem` |
| `example_generator` | `generate_rss` and the serialisation helpers |
| `example_parser` | `parse_rss` on sample feeds |
| `example_validator` | `RssFeedValidator` and the field validators |
| `example_error` | `RssError` variants and their messages |
| `example_macros` | The builder macros |
| `example_lib` | `quick_rss` and the crate-level helpers |

The demo at the top of this README runs the first four:
[`.github/demo.tape`](https://github.com/sebastienrousseau/rssgen/blob/main/.github/demo.tape),
recorded with `make demo` ([VHS](https://github.com/charmbracelet/vhs)).

---

## When not to use rss-gen

Honestly:

- **You need typed podcast or Dublin Core fields.** rss-gen has no
  iTunes, Dublin Core or Media RSS types; a [parser hook](#parser-hooks)
  can read such elements, but the generator cannot write them. `rss`
  has typed modules for iTunes, Dublin Core and Syndication.
- **You need JSON Feed.** rss-gen reads and writes XML only. `feed-rs`
  reads JSON Feed.
- **You are building a reader for the open web.** `parse_rss` maps
  everything onto the RSS model: it does not report which RSS version
  it read, and Atom-only data (contributors, content types, multiple
  links per entry) does not survive the mapping. `feed-rs` has one
  model built for reading every format.
- **Feeds are larger than memory.** `generate_rss` and `generate_atom`
  return the whole document as one `String`, and `parse_rss` takes the
  whole input as a `&str`; there is no streaming writer or
  `Read`-based parser.
- **You need to tighten parse limits.** Parsing uses oxml's defaults
  and rss-gen exposes no way to change them.
- **You need a stable API today.** Until `0.1.0`, any `0.0.x` release
  may break the API (see [Stability guarantees](#stability-guarantees)).

---

## Development

```bash
make ci                                       # fmt, clippy, docs, tests, cargo deny, version check
cargo test --workspace --all-features         # 204 tests, plus the doctests
cargo clippy --workspace --all-targets --all-features -- -D warnings
cargo fmt --all -- --check
make versions                                 # version agreement, and the release-page steps against stubs
cargo bench --bench benchmark                 # Criterion harness
make demo                                     # re-record .github/demo.gif with VHS
cargo +nightly fuzz run fuzz_rss_parsing      # needs cargo-fuzz
```

CI runs on pushes to `main` and `feat/**` branches and on every pull
request: formatting, Clippy and tests on
Linux, tests on macOS and Windows, `cargo audit`, `cargo deny`, CodeQL,
dependency review (pull requests), the MSRV build, Miri over the
library's unit tests, coverage with `cargo llvm-cov`, and the release
version check. See
[CONTRIBUTING.md](https://github.com/sebastienrousseau/rssgen/blob/main/CONTRIBUTING.md)
for PR guidelines.

---

## Security

Report a vulnerability privately through GitHub's private vulnerability
reporting:
<https://github.com/sebastienrousseau/rssgen/security/advisories/new>.
Do not open a public issue for it. The policy, response times and
supported versions are in
[`.github/SECURITY.md`](https://github.com/sebastienrousseau/rssgen/blob/main/.github/SECURITY.md).

Posture:

- **No `unsafe` code.** `#![forbid(unsafe_code)]` is set at the crate
  root: no FFI to a C XML parser, no raw-pointer dereferences, no
  `unsafe` blocks in the generator, parser, validator, or sanitiser.
  Dependencies and the Rust runtime remain part of the trust boundary.
- **Parsing is bounded by oxml.** `parse_rss` and `detect_feed_format`
  read through oxml's streaming reader with its default limits: nesting
  depth and entity expansion are capped, and external entities are
  never fetched. rss-gen 0.0.15 pins `oxml = "=0.0.22"`, which carries
  the fixes for GHSA-ccjf-58vf-f66c and GHSA-jxm2-mmgm-ggm5.
- **Input bounds on generation.** The constants in
  [Constants and limits](#constants-and-limits) cap field lengths
  where the table says; `generate_rss` does not enforce
  `MAX_FEED_SIZE` by itself, so call `RssData::validate_size` first
  when feed content comes from untrusted input.
- **Content sanitisation.** Text written into a feed has control
  characters other than `\n`, `\r` and `\t` removed and is escaped by
  the serialiser. `sanitize_content` does the same for callers that
  build markup themselves, escaping `&`, `<`, `>`, `"` and `'`.
- **URL hygiene.** Channel-level `link` requires an absolute `http` /
  `https` URL. Item-level `link` follows RSS 2.0 §5.7 and permits
  relative paths, but rejects whitespace and control characters that
  would otherwise break feed-reader parsers.
- **Supply chain.** `cargo audit`, `cargo deny` and CodeQL run on every
  CI run, and dependency review on pull requests. Dependabot proposes Cargo minor and patch updates as one
  weekly group, and GitHub Actions updates as another. OpenSSF
  Scorecard publishes its score (see the badge).

Fuzzing: five `cargo fuzz` targets in
[`fuzz/`](https://github.com/sebastienrousseau/rssgen/tree/main/fuzz)
cover RSS parsing, RSS generation, date parsing, content sanitisation
and URL validation. They run locally, not in CI: there is no per-push
regression replay and no committed seed corpus, and rss-gen is not in
OSS-Fuzz. The property tests (`tests/property_tests.rs`) run with every
CI test run.

---

## Documentation

- **User manual:** none yet; this README and the API reference are the
  guide.
- **API reference:** [docs.rssgen.co](https://docs.rssgen.co), built
  from `main`; [docs.rs/rss-gen](https://docs.rs/rss-gen) for each
  published version.
- **Developer docs:** [CONTRIBUTING.md](https://github.com/sebastienrousseau/rssgen/blob/main/CONTRIBUTING.md).
- **Family map:** [The rss-gen ecosystem](#the-rss-gen-ecosystem).

| Document | Covers |
| :--- | :--- |
| [`CHANGELOG.md`](https://github.com/sebastienrousseau/rssgen/blob/main/CHANGELOG.md) | Per-release notes following Keep a Changelog 1.1.0. |
| [`docs/POLICIES.md`](https://github.com/sebastienrousseau/rssgen/blob/main/docs/POLICIES.md) | MSRV, versioning, output stability, deprecation and support policy. |
| [`docs/COMPARISON.md`](https://github.com/sebastienrousseau/rssgen/blob/main/docs/COMPARISON.md) | rss-gen against `rss`, `atom_syndication` and `feed-rs`, with sources. |
| [`docs/BENCHMARKS.md`](https://github.com/sebastienrousseau/rssgen/blob/main/docs/BENCHMARKS.md) | Benchmark method, environment and full results. |
| [`docs/release-notes/`](https://github.com/sebastienrousseau/rssgen/tree/main/docs/release-notes) | Per-release highlights; the release page's Highlights section is taken from these. |
| [`docs/MIGRATION-0.0.5-to-0.0.6.md`](https://github.com/sebastienrousseau/rssgen/blob/main/docs/MIGRATION-0.0.5-to-0.0.6.md) | Mechanical migration guide for the v0.0.6 API breaks (`ValidationErrors` payload, `parse_date` return type, removed deps). |
| [`docs/adr/`](https://github.com/sebastienrousseau/rssgen/tree/main/docs/adr) | Architecture Decision Records: structured `ValidationError`, `time`-only date stack, Atom as a sibling module. |
| [`.github/SECURITY.md`](https://github.com/sebastienrousseau/rssgen/blob/main/.github/SECURITY.md) | Coordinated-disclosure policy. |
| [`AUTHORS.md`](https://github.com/sebastienrousseau/rssgen/blob/main/AUTHORS.md) | Contributor roll. |

---

## Stability guarantees

- **SemVer axis.** Until `0.1.0`, every `0.0.x` release may break the
  public API; that is what `0.0.x` means here. Releases move in `0.0.1`
  steps, and each one's breaking changes are listed in `CHANGELOG.md`.
- **Output stability.** The XML that `generate_rss` and `generate_atom`
  write is part of the contract: a change to it (element order,
  escaping, namespace declarations, whitespace) is a breaking change
  even when no signature moves, and the changelog lists it as one.
- **Deprecation.** Before `0.1.0` no deprecation window is promised.
  From `0.1.0`, an item to be removed is first marked `#[deprecated]`,
  naming its replacement, and keeps working for at least one minor
  release.
- **Minimum toolchain.** Rust 1.89.0, built by CI on every run. The
  floor may rise in any `0.0.x` release, only when a dependency or a
  language feature needs it; the changelog names the new floor and the
  reason. No Linux distribution's packaged toolchain is promised to
  build rss-gen.

Full policy: [`docs/POLICIES.md`](https://github.com/sebastienrousseau/rssgen/blob/main/docs/POLICIES.md).

---

## License

Licensed under either of

- Apache License, Version 2.0 ([LICENSE-APACHE](https://github.com/sebastienrousseau/rssgen/blob/main/LICENSE-APACHE) or <https://www.apache.org/licenses/LICENSE-2.0>)
- MIT license ([LICENSE-MIT](https://github.com/sebastienrousseau/rssgen/blob/main/LICENSE-MIT) or <https://opensource.org/licenses/MIT>)

at your option.

**THE ARCHITECT**: [Sebastien Rousseau](https://sebastienrousseau.com)

**THE ENGINE**: [EUXIS](https://euxis.co), Enterprise Unified Execution Intelligence System

<p align="right"><a href="#contents">Back to Top</a></p>
