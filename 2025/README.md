# Advent of Code 2025

[All years](../README.md) · [Puzzle calendar](https://adventofcode.com/2025)

This year's project is an Express app with a form for entering puzzle input. The [Day 1 solver](solutions/day1.js) is unfinished, and the form does not yet run it.

## Start the app

With Node.js and npm installed, run these commands from the repository root.

```sh
cd 2025
npm ci
npm start
```

Open [localhost:3000](http://localhost:3000) in your browser. If you set `PORT`, use that port instead. Press Ctrl+C to stop the server.

## Explore the code

- [Home route](routes/index.js) renders the [Handlebars form](views/index.hbs).
- [Day 1](https://adventofcode.com/2025/day/1) is the puzzle behind the [dial implementation](solutions/day1.js).
