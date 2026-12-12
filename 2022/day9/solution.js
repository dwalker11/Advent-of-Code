const fs = require("fs")

const grid = createGrid()
const steps = getSteps()
const set = new Set()

const head = [grid.length - 1, 0]
const tail = [...head]

for (let step of steps) {
  const [direction, count] = step.split(" ")

  for (let i = 0; i < count; i++) {
    moveHead(head, direction)
    moveTail(head, tail)
    set.add(tail.join(","))
  }
}

console.log("Unique visits:", set.size)

function createGrid() {
  const g = Array.of(null, null, null, null, null)
  return g.map(() => Array.of(null, null, null, null, null))
}

function getSteps() {
  const input = fs.readFileSync("day9/input.txt", "utf-8")
  return input.split("\n")
}

function moveHead(position, direction) {
  if (direction === "U") {
    position[0] -= 1
  } else if (direction === "D") {
    position[0] += 1
  } else if (direction === "L") {
    position[1] -= 1
  } else if (direction === "R") {
    position[1] += 1
  }
}

function moveTail(hPosition, tPosition) {
  // if touching then do nothing
  // if head is two steps away in the same column or same row then move one step towards it in same direction
  // else move diagonally to touch head
}
