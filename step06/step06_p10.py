items = []

item = input("Item (done to stop): ")

while item != "done":
    items.append(item)
    item = input("Item (done to stop): ")

print(f"You packed {len(items)} items:")
for thing in items:
    print(f"- {thing}")