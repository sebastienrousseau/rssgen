<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Benchmarks

Two harnesses measure rss-gen, and both are in the repository so every
figure below can be regenerated:

- **`benches/criterion.rs`** (`cargo bench --bench benchmark`):
  Criterion micro-benchmarks of generation, parsing, format detection
  and validation on synthetic feeds of 10, 100 and 1,000 items.
- **`examples/stress_huge_feed.rs`**
  (`cargo run --release --example stress_huge_feed`): one wall-clock
  pass over a 50,000-item RSS 2.0 feed and a 50,000-entry Atom 1.0
  feed.

`benches/stress_test.rs` (`cargo bench --bench stress_test`) also
exists; it was not run for this page.

## Environment

All figures below were measured on 2026-12-09 at the 0.0.15 release:

| | |
| :--- | :--- |
| CPU | AMD Ryzen AI 9 HX 370 (24 threads) |
| Memory | 15 GiB |
| OS | Linux 7.3.6 (CachyOS) |
| Toolchain | rustc 1.98.0, Criterion 0.8, `bench` profile (optimised, with debug info) |
| Load | Not an idle machine: the 1-minute load average was 17.6 when the Criterion run started and 7.5 when it ended |

Treat the numbers as ratios between rows rather than absolutes: the
same binary on a loaded machine and an idle one can differ several
times over.

## Criterion results

Medians, with Criterion's 95% confidence interval in brackets. A
"small" feed has 10 items, "medium" 100 and "large" 1,000; each RSS
item carries a title, link, description, GUID and date, and each Atom
entry an id, title, update time and summary.

| Benchmark | Median | Interval |
| :--- | ---: | :--- |
| `Generate RSS/Small` | 35.5 µs | 35.5 – 35.6 µs |
| `Generate RSS/Medium` | 319 µs | 319 – 320 µs |
| `Generate RSS/Large` | 3.66 ms | 3.66 – 3.67 ms |
| `Parse RSS/Small` | 53.0 µs | 52.9 – 53.2 µs |
| `Parse RSS/Medium` | 405 µs | 404 – 405 µs |
| `Parse RSS/Large` | 3.84 ms | 3.83 – 3.85 ms |
| `Generate Atom 1.0/Small (10)` | 21.4 µs | 21.3 – 21.5 µs |
| `Generate Atom 1.0/Medium (100)` | 365 µs | 338 – 398 µs |
| `Generate Atom 1.0/Large (1000)` | 2.44 ms | 2.40 – 2.49 ms |
| `Detect feed format/RSS (small)` | 4.65 µs | 4.63 – 4.66 µs |
| `Detect feed format/RSS (large)` | 322 µs | 320 – 324 µs |
| `Detect feed format/Atom (small)` | 5.37 µs | 5.36 – 5.38 µs |
| `Detect feed format/Atom (large)` | 371 µs | 370 – 371 µs |
| `Validate/RSS validate (1000 items)` | 189 ns | 189 – 189 ns |
| `Validate/Atom validate (1000 entries)` | 42.4 µs | 42.3 – 42.5 µs |

What the rows show:

- **Generation and parsing grow roughly in proportion** to the item
  count: from 100 to 1,000 items the time grows between 6.7 times
  (Atom generation) and 11.5 times (RSS generation).
- **Format detection stops at the first start element**, but it still
  grows with the input (4.65 µs on 10 items, 322 µs on 1,000), because
  oxml's reader prepares the whole input before the first event.
- **`RssData::validate` does not visit items.** It checks the channel
  only, so its cost does not depend on the item count. Atom validation
  checks every entry, hence the gap between the two `Validate` rows.

## 50,000-item stress run

`cargo run --release --example stress_huge_feed`, two consecutive runs
on the same machine (1-minute load average 3.4 to 3.7):

| Stage | Run 1 | Run 2 |
| :--- | ---: | ---: |
| Build the 50,000-item `RssData` | 31 ms | 21 ms |
| `generate_rss` (14,306,087 bytes) | 232 ms | 155 ms |
| Build the 50,000-entry `AtomFeed` | 19 ms | 13 ms |
| `generate_atom` (8,666,951 bytes) | 167 ms | 113 ms |
| `detect_feed_format` on both documents (22,973,038 bytes) | 54.7 ms | 35.7 ms |

The example fails if a generate stage exceeds 1,000 ms.

## Not measured

- **Comparisons with other crates.** No benchmark here runs `rss`,
  `atom_syndication` or `feed-rs`; see [`COMPARISON.md`](COMPARISON.md)
  for what was compared and how.
- **Memory.** `benches/stress_test.rs` counts peak allocation, but it
  was not run for this page.
