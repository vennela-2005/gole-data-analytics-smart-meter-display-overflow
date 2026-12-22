# Q3 - Smart Meter Display Overflow
# Repo: gole-data-analytics-smart-meter-display-overflow
# Display: 5-digit (0 to 99999), 99999 dhataka 00000 ki wrap avuthundi

MAX_DISPLAY = 99999
DISPLAY_DIGITS = 5

def gole_number(n: int) -> int:
    """Gole logic: display lo last 5 digits matrame kanipisthayi"""
    return n % (10 ** DISPLAY_DIGITS)

def simulate(readings):
    results = []
    prev_raw = 0
    total = 0

    for i, raw in enumerate(readings):
        displayed = gole_number(raw)
        overflow = displayed < gole_number(prev_raw) and raw > prev_raw

        if i > 0:
            if overflow:
                consumption = (MAX_DISPLAY - gole_number(prev_raw)) + displayed + 1
            else:
                consumption = displayed - gole_number(prev_raw)
            total += consumption
        else:
            consumption = 0

        results.append((i + 1, raw, displayed, overflow, consumption, total))
        prev_raw = raw

    return results, total

def main():
    readings = [99850, 99920, 99999, 100050, 100120, 101500, 199999, 200010]
    results, total = simulate(readings)

    print("Step | Raw    | Displayed | Overflow | Consumption | Total")
    print("-" * 62)
    for s, raw, disp, ovf, cons, tot in results:
        print(f"{s:4} | {raw:6} | {disp:9} | {str(ovf):8} | {cons:11} | {tot}")

    print("\nFinal Total Consumption:", total)
    print("Overflow detected:", any(r[3] for r in results))
    print("Note: Display wraps 99999 -> 00000, raw keeps increasing.")

if __name__ == "__main__":
    main()
