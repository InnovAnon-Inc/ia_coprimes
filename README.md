# ia_coprimes

## Overview

The `ia_coprimes` module provides functions for generating coprime pairs, Farey sequences, and the Calkin-Wilf tree. It includes mathematical functions that are useful in number theory and cryptography, particularly for generating rational numbers and exploring relationships between integers.

### Features

- **Coprime Generation**: Generates pairs of coprime integers using various methods.
- **Farey Sequence**: Generates the Farey sequence of a given order.
- **Calkin-Wilf Tree**: Generates rational numbers in the Calkin-Wilf tree, which provides a unique representation of positive rational numbers.

## Functions

### `child1(m: int, n: int) -> Tuple[int, int]`

Generates a child node from two coprime integers `m` and `n`.

### `child2(m: int, n: int) -> Tuple[int, int]`

Generates another child node from two coprime integers `m` and `n`.

### `child3(m: int, n: int) -> Tuple[int, int]`

Generates a third child node from two coprime integers `m` and `n`.

### `coprimes() -> Iterable[Tuple[int, int]]`

Yields pairs of coprime integers, starting from predefined roots and generating new pairs using child functions.

### `farey(n: int) -> Iterable[Tuple[int, int]]`

Generates the Farey sequence of order `n`.

### `calkin_wilf() -> Iterable[Tuple[int, int]]`

Generates rational numbers in the Calkin-Wilf tree.

### `parent(a: int, b: int) -> Tuple[int, int]`

Calculates the parent of a given coprime pair `(a, b)`.

### `pythagorean(n: Optional[int] = None) -> Iterable[Tuple[int, int, int]]`

Generates Pythagorean triples using matrix transformations.

## Usage

To use the module, you can run the script directly, which includes example calculations:

```python
if __name__ == '__main__':
    cnt = 1
    for a, b in coprimes():
        print(a, b)
        cnt += 1
        if cnt == 20:
            break
```

## Requirements

This module requires the `numpy` library. You can install it using pip:

```bash
pip install numpy
```

## Author

This module is developed by InnovAnon, Inc.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

-- you.com
