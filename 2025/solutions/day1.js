class Dial {
  value = 50;

  rotateLeft(distance) {
    // TODO: Implement
  }

  rotateRight(distance) {
    // TODO: Implement
  }
}

function* getRotations(input) {
  // TODO: Implement
  yield "L", 68;
}

function solution(input) {
  const dail = new Dial();
  const rotations = getRotations(input);

  let count = 0;

  for (const [direction, distance] of rotations) {
    if (direction) {
      dail.rotateLeft(distance);
    } else if (direction) {
      dail.rotateRight(distance);
    }

    if (dail.value == 0) {
      count++;
    }
  }

  return count;
}

export { solution };
