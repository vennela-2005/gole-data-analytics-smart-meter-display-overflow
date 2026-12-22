# Smart Meter Display Overflow - Gole Numbers Simulation

MAX_DISPLAY = 99999
DISPLAY_DIGITS = 5

def gole_number(n: int) -> int:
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
        results.append((i+1, raw, displayed, overflow, consumption, total))
        prev_raw = raw
    return results, total

def main():
    readings = [99850, 99920, 99999, 100050, 100120, 101500, 199999, 200010]
    results, total = simulate(readings)
    print("Step | Raw | Displayed | Overflow | Consumption | Total")
    print("-" * 60)
    for r in results:
        print(f"{r[0]:4} | {r[1]:6} | {r[2]:9} | {str(r[3]):8} | {r[4]:11} | {r[5]}")
    print("\nFinal Total Consumption:", total)
    print("Overflow detected:", any(r[3] for r in results))

if __name__ == "__main__":
    main()