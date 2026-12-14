times = [48, 52, 45, 50, 47]

fastest_first = sorted(times)
slowest_first = sorted(times, reverse=True)

print(f"Fastest first: {fastest_first}")
print(f"Slowest first: {slowest_first}")
print(f"Original:      {times}")