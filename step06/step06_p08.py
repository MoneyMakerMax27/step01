temperatures = [61, 58, 67, 72, 64, 59, 70]

highest = temperatures[0]
for temp in temperatures:
    if temp > highest:
        highest = temp

# Output
print(f"Highest: {highest}")