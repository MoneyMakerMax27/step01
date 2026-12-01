total = 11.00

day = input("day: ")
three_d = input("3d movie? (Y/N): ")

if day.lower() == "tuesday":
    total = total - 3.00
if three_d.lower() == "y":
    total = total + 2.50
print(f"total ${total:.2f}")
