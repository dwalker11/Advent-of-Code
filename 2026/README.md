# Advent of Code 2026

[All years](../README.md) · [Puzzle calendar](https://adventofcode.com/2026)

Each day has its own directory under [src/](src/), with a `solution.clj` file and its matching `input.txt`.

| Puzzle | Namespace | Source |
| --- | --- | --- |
| [Day 1](https://adventofcode.com/2026/day/1) | `day1.solution` | [day1/solution.clj](src/day1/solution.clj) |
| [Day 2](https://adventofcode.com/2026/day/2) | `day2.solution` | [day2/solution.clj](src/day2/solution.clj) |

## Start a REPL

With the Clojure CLI installed, start from the repository root.

```sh
cd 2026
clojure -M
```

The CLI reads [deps.edn](deps.edn) to select Clojure 1.12.5 and put `src/` on the classpath. Each namespace reads its input from the same directory as its source file.
