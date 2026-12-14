temperatures = [61, 58, 67, 72, 64, 59, 70]

lowest = temperatures[0]
for temp in temperatures:
    if temp < lowest:
        lowest = temp

lowest_index = temperatures.index(lowest)
print(f"Lowest: {lowest} on day {lowest_index + 1}")