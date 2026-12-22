# Q3 - Smart Meter Display Overflow

## Approach
Documented simulation, synthetic data only, as allowed when no fitting open data is found. Simulated readings, meter IDs, and tariffs. Compared decimal length vs Gole length for 6-char and 8-char displays.

## Rule
1 Gole digit = 2 decimal digits, e.g. 123456 -> 12|34|56 -> 3 Gole digits.
Gole digits = ceil(decimal digits / 2)
Overflow if digits > display size (6 or 8).

## Code
```python
import math, random
random.seed(0)

def decimal_digits(n):
    return len(str(int(n)))

def gole_digits(n):
    return math.ceil(decimal_digits(n) / 2)

def overflow_pct(values, display):
    over_dec = sum(1 for v in values if decimal_digits(v) > display)
    over_gole = sum(1 for v in values if gole_digits(v) > display)
    return round(over_dec / len(values) * 100, 2), round(over_gole / len(values) * 100, 2)

readings = [random.randint(0, 99999999) for _ in range(500)]
ids = [random.randint(100000, 9999999999) for _ in range(500)]
tariffs = [random.randint(100, 9999) for _ in range(500)]

for name, values in [("Readings", readings), ("Meter IDs", ids), ("Tariffs", tariffs)]:
    print(name, "6-char decimal/gole %:", overflow_pct(values, 6))
    print(name, "8-char decimal/gole %:", overflow_pct(values, 8))

    
