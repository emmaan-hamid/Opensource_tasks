### E1: Predict and Check Operators

| Expression      | Prediction / Output               |
| --------------- | --------------------------------- |
| `7 / 2`         | `3.5`                             |
| `7 // 2`        | `3`                               |
| `-7 // 2`       | `-4`                              |
| `7 % 3`         | `1`                               |
| `divmod(17, 5)` | `(3, 2)`                          |
| `2 ** 100`      | `1267650600228229401496703205376` |

### E2: Split Rs 100 Among 3 People

- Each person receives Rs 33.33.
- Total distributed is Rs 99.99.
- Missing paisa is Rs 0.01.

### E3: Sales Tax and Tip

| Calculation    | Amount     |
| -------------- | ---------- |
| Original bill  | Rs 1000.00 |
| 16% sales tax  | Rs 160.00  |
| Bill after tax | Rs 1160.00 |
| 10% tip        | Rs 116.00  |
| Final total    | Rs 1276.00 |

### E4: Decimal Precision

- `Decimal(0.1)` prints a longer decimal value due to floating-point approximation.
- `Decimal("0.1")` prints exactly `0.1`.

Python floats store many decimal fractions as binary approximations. Passing a float to `Decimal` preserves its approximation, while passing a string creates the intended exact decimal value.
