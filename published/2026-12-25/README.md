# December 24 and 25, 2026: our first runs of these tests

Our own runs of tests that RunsOn, AIMultiple and BoxRouter publish. They ran in a private repository, so there are no public
logs for them: the raw times are in [results.json](results.json). The [runs of December 27](../2026-12-27/README.md) repeat
the builds with a public log for each one, and the starts, resumes and 7-Zip runs with more tries.

| Test | Quiet Robot | Runs | Place then |
|---|---|---|---|
| RunsOn, Node build, Ultra | **40.5 s** (40 and 41) | 2 | 2nd of 22 |
| RunsOn, Rust build, Ultra | **96 s** (95 and 97) | 2 | 2nd of 23, level with StarSling |
| AIMultiple, start a sandbox, Eco | **0.36 s** (0.33 to 0.74) | 20 | 1st of 12 |
| AIMultiple, resume after a 1 minute pause, Eco | **0.44 s** | 20 | 3rd of 9, against pauses of 1 hour |
| AIMultiple, ten starts at once, Eco | **0.66 s** | 2 rounds | 4th of 11 |
| AIMultiple, build job in a sandbox, Eco | **90.5 s** | 20 | 8th of 12 |
| BoxRouter, single-core performance (7-Zip, one thread), on our Performance size | **8,294 MIPS** (8,051 to 8,555) | 3 | level for 1st of 15 |
| BoxRouter, performance on both vCPUs (7-Zip, two threads), on our Performance size | **13,613 MIPS** (13,532 to 13,729) | 3 | 7th of 15 |

Medians. We placed ourselves among the results each benchmark publishes. None of them lists us yet.

## RunsOn's builds on Ultra

RunsOn's own steps, 4 vCPU and 16 GB, December 25. Whole seconds, from GitHub's step times.

| Round | Started | Node steps, seconds | Total |
|---|---|---|---|
| 1 | 13:36 UTC | toolchain 0, clone 1, bun install 7, typecheck 32 | 40 s |
| 2 | 13:36 UTC | toolchain 1, clone 1, bun install 7, typecheck 32 | 41 s |

| Round | Started | Rust steps, seconds | Total |
|---|---|---|---|
| 1 | 13:38 UTC | checkout 0, system packages 4, toolchain 5, cargo fmt 1, cargo test 56, cargo clippy 25, cargo clippy (no features) 6 | 97 s |
| 2 | 13:39 UTC | checkout 0, system packages 3, toolchain 6, cargo fmt 0, cargo test 55, cargo clippy 25, cargo clippy (no features) 6 | 95 s |

RunsOn's Docker build took Ultra 396 s that day, about 7th of 19. One more of its builds ran once, too few to quote.

## Read this before quoting a number

- Two runs are few. The five public rounds of December 27 took a little longer: 42.9 s on Node and 100.2 s on Rust.
- The gap to the next service is small in several of these. Treat a second on a build, or 0.02 s on a start, as a tie.
- AIMultiple doesn't say where it times from. We timed from GitHub's machines in the US.
- Eco runners ran the builds too. They share their CPU, are slower and are not in this set.
