# Advent of Code

My solutions and work in progress for [Advent of Code](https://adventofcode.com/), an annual series of programming puzzles. Browse the [puzzle archive](https://adventofcode.com/events) to try a puzzle before reading the code.

## Repository guide

| Folder | Language | What's inside |
| --- | --- | --- |
| [2019](2019/) | JavaScript | The same eight solution scripts as Days 1–8 in 2022 |
| [2022](2022/) | JavaScript | Days 1–9, each with a `solution.js` and `input.txt` |
| [2024](2024/) | Python | Days 1–5, with [tests for Day 5](2024/day5/test_solution.py) |
| [2025](2025/) | JavaScript | An Express web app and a [partial Day 1 solution](2025/solutions/day1.js) |
| [2026](2026/) | Clojure | Day 1 and 2 files in [src/](2026/src/) with puzzle inputs in [inputs/](2026/inputs/) |

## Run a solution

Start each example at the repository root. The JavaScript and Python scripts read input paths relative to the year directory, so change into that directory first.

### 2022 · Node.js

```sh
cd 2022
node day1/solution.js
```

### 2024 · Python 3

```sh
cd 2024
python3 day1/solution.py
```

For another day, replace `day1` with the folder you want to run.

### 2025 · Express

```sh
cd 2025
npm ci
npm start
```

Open [localhost:3000](http://localhost:3000) to view the puzzle input form. The solver is still in progress.

### 2026 · Clojure

Start a REPL with the Clojure CLI. The project's [deps.edn](2026/deps.edn) puts `src/` on the classpath.

```sh
cd 2026
clojure -M
```
